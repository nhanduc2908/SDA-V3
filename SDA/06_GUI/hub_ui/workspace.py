"""Tkinter Phase 11 workspace: Dynamic Sidebar, Dashboard, System Detail."""

from __future__ import annotations

import queue
import threading
import tkinter as tk
from tkinter import ttk
from typing import Any, Iterable, Optional

from .gateway import HubWorkspaceController
from .models import DashboardModel, SystemDetailModel, WorkspaceSnapshot


HEALTH_LABELS = {
    "online": "Online",
    "degraded": "Degraded",
    "offline": "Offline",
    "unknown": "Unknown",
}


class HubWorkspace:
    """Unified, role-filtered desktop workspace backed by HUB APIs."""

    def __init__(
        self,
        parent: Optional[tk.Misc],
        user_data: Optional[dict[str, Any]] = None,
        controller: Optional[HubWorkspaceController] = None,
    ) -> None:
        self.user_data = dict(user_data or {})
        self.role = str(self.user_data.get("role") or "guest").strip().lower()
        self.controller = controller or HubWorkspaceController(role=self.role)
        self.window = tk.Toplevel(parent) if parent is not None else tk.Tk()
        self.window.title("SDA Control Plane")
        self.window.geometry("1280x780")
        self.window.minsize(980, 620)

        self._result_queue: queue.Queue[tuple[str, int, Any]] = queue.Queue()
        self._generation = 0
        self._closed = False
        self._snapshot: Optional[WorkspaceSnapshot] = None
        self._dashboard_model: Optional[DashboardModel] = None
        self._selected_system_id: Optional[str] = None

        self.status_var = tk.StringVar(value="Đang kết nối HUB...")
        self.search_var = tk.StringVar()
        self._build_shell()
        self.window.bind("<Destroy>", self._on_destroy, add="+")
        self.window.after(50, self.refresh)
        self.window.after(100, self._poll_results)

    def _build_shell(self) -> None:
        style = ttk.Style(self.window)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("SDAHeader.TFrame", background="#172033")
        style.configure(
            "SDAHeader.TLabel",
            background="#172033",
            foreground="#FFFFFF",
            font=("Segoe UI", 17, "bold"),
        )
        style.configure("SDAMuted.TLabel", foreground="#64748B")
        style.configure("SDAKpi.TLabel", font=("Segoe UI", 20, "bold"))

        header = ttk.Frame(self.window, style="SDAHeader.TFrame", padding=(18, 12))
        header.pack(fill="x")
        ttk.Label(
            header,
            text="SDA | CONTROL PLANE",
            style="SDAHeader.TLabel",
        ).pack(side="left")
        account = self.user_data.get("fullname") or self.user_data.get("username") or "unknown"
        ttk.Label(
            header,
            text=f"{account} | {self.role}",
            background="#172033",
            foreground="#B8C4D9",
        ).pack(side="right", padx=(12, 0))
        self.refresh_button = ttk.Button(header, text="Làm mới", command=self.refresh)
        self.refresh_button.pack(side="right")

        body = ttk.Frame(self.window)
        body.pack(fill="both", expand=True)
        self.sidebar_outer = ttk.Frame(body, width=285, padding=(10, 10))
        self.sidebar_outer.pack(side="left", fill="y")
        self.sidebar_outer.pack_propagate(False)
        self._build_scrollable_sidebar()

        self.content = ttk.Frame(body, padding=(18, 14))
        self.content.pack(side="left", fill="both", expand=True)
        self._show_message("Đang tải dashboard từ HUB Control Plane...")

        status = ttk.Label(
            self.window,
            textvariable=self.status_var,
            style="SDAMuted.TLabel",
            anchor="w",
            padding=(12, 5),
        )
        status.pack(fill="x", side="bottom")

    def _build_scrollable_sidebar(self) -> None:
        ttk.Label(
            self.sidebar_outer,
            text="Navigation",
            font=("Segoe UI", 12, "bold"),
        ).pack(fill="x", pady=(0, 8))
        canvas = tk.Canvas(
            self.sidebar_outer,
            borderwidth=0,
            highlightthickness=0,
            width=250,
        )
        scrollbar = ttk.Scrollbar(
            self.sidebar_outer, orient="vertical", command=canvas.yview
        )
        self.sidebar = ttk.Frame(canvas)
        window_id = canvas.create_window((0, 0), window=self.sidebar, anchor="nw")
        self.sidebar.bind(
            "<Configure>",
            lambda _event: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(window_id, width=event.width),
        )
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    @staticmethod
    def _clear(container: tk.Misc) -> None:
        for child in container.winfo_children():
            child.destroy()

    def _show_message(self, message: str) -> None:
        self._clear(self.content)
        ttk.Label(
            self.content,
            text=message,
            wraplength=760,
            justify="left",
            font=("Segoe UI", 12),
        ).pack(anchor="w", pady=24)

    def refresh(self) -> None:
        if self._closed:
            return
        self._generation += 1
        generation = self._generation
        self.refresh_button.configure(state="disabled")
        self.status_var.set("Đang đồng bộ navigation, systems và health từ HUB...")

        def worker() -> None:
            try:
                snapshot = self.controller.load(refresh_health=True)
                self._result_queue.put(("snapshot", generation, snapshot))
            except Exception as exc:
                self._result_queue.put(("error", generation, str(exc)))

        threading.Thread(target=worker, name="sda-hub-gui-load", daemon=True).start()

    def _poll_results(self) -> None:
        if self._closed:
            return
        try:
            while True:
                kind, generation, payload = self._result_queue.get_nowait()
                if generation != self._generation:
                    continue
                if kind == "snapshot":
                    self._apply_snapshot(payload)
                elif kind == "detail":
                    self._render_system_detail(payload)
                else:
                    self.refresh_button.configure(state="normal")
                    self.status_var.set(f"HUB error: {payload}")
                    self._show_message(
                        "Không thể tải dữ liệu HUB. Đăng nhập vẫn được giữ nguyên; "
                        f"hãy kiểm tra Control Plane rồi thử lại.\n\n{payload}"
                    )
        except queue.Empty:
            pass
        try:
            self.window.after(100, self._poll_results)
        except tk.TclError:
            self._closed = True

    def _apply_snapshot(self, snapshot: WorkspaceSnapshot) -> None:
        self._snapshot = snapshot
        self._dashboard_model = snapshot.dashboard
        self.refresh_button.configure(state="normal")
        self._render_sidebar(snapshot)
        if self._selected_system_id:
            selected = snapshot.dashboard.get_system(self._selected_system_id)
            if selected is not None:
                self.show_system_detail(selected.system_id)
                return
        self._render_dashboard()
        self.status_var.set(
            f"HUB synchronized | role={self.role} | "
            f"systems={snapshot.dashboard.total_systems} | "
            f"groups={len(snapshot.sidebar.groups)}"
        )

    def _render_sidebar(self, snapshot: WorkspaceSnapshot) -> None:
        self._clear(self.sidebar)
        overview_text = " ".join(
            part
            for part in (
                snapshot.sidebar.overview_icon,
                snapshot.sidebar.overview_label,
            )
            if part
        )
        ttk.Button(
            self.sidebar,
            text=overview_text or "Overview",
            command=self.show_dashboard,
        ).pack(fill="x", pady=(0, 7))

        for group in snapshot.sidebar.groups:
            group_box = ttk.LabelFrame(
                self.sidebar,
                text=" ".join(part for part in (group.icon, group.label) if part),
                padding=(5, 5),
            )
            group_box.pack(fill="x", pady=4)
            for item in group.items:
                health = f" {item.health}" if item.health else ""
                text = " ".join(part for part in (item.icon, item.label) if part) + health
                ttk.Button(
                    group_box,
                    text=text.strip(),
                    command=lambda system_id=item.system_id: self.show_system_detail(system_id),
                ).pack(fill="x", pady=1)

    def show_dashboard(self) -> None:
        self._selected_system_id = None
        if self._dashboard_model is not None:
            self._render_dashboard()

    def _render_dashboard(self) -> None:
        model = self._dashboard_model
        if model is None:
            self._show_message("Dashboard chưa có dữ liệu.")
            return
        self._clear(self.content)
        title_row = ttk.Frame(self.content)
        title_row.pack(fill="x")
        ttk.Label(
            title_row,
            text="Dashboard",
            font=("Segoe UI", 20, "bold"),
        ).pack(side="left")
        ttk.Label(
            title_row,
            text=f"Role scope: {model.role}",
            style="SDAMuted.TLabel",
        ).pack(side="right")

        metrics = ttk.Frame(self.content)
        metrics.pack(fill="x", pady=(14, 12))
        cards = (
            ("Systems", model.total_systems),
            ("Online", model.online_systems),
            ("Attention", model.attention_systems),
            ("Groups", len(model.group_counts)),
        )
        for index, (label, value) in enumerate(cards):
            card = ttk.LabelFrame(metrics, text=label, padding=(14, 8))
            card.grid(row=0, column=index, padx=(0, 8), sticky="nsew")
            metrics.columnconfigure(index, weight=1)
            ttk.Label(card, text=str(value), style="SDAKpi.TLabel").pack(anchor="w")

        filter_row = ttk.Frame(self.content)
        filter_row.pack(fill="x", pady=(0, 8))
        ttk.Label(filter_row, text="Tìm hệ thống:").pack(side="left")
        search = ttk.Entry(filter_row, textvariable=self.search_var)
        search.pack(side="left", fill="x", expand=True, padx=(8, 0))
        search.bind("<KeyRelease>", lambda _event: self._populate_system_table())

        columns = ("id", "name", "group", "status", "health")
        self.system_table = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings",
            selectmode="browse",
        )
        headings = {
            "id": "ID",
            "name": "System",
            "group": "Group",
            "status": "Lifecycle",
            "health": "Health",
        }
        widths = {"id": 90, "name": 300, "group": 130, "status": 110, "health": 110}
        for column in columns:
            self.system_table.heading(column, text=headings[column])
            self.system_table.column(column, width=widths[column], anchor="w")
        self.system_table.pack(fill="both", expand=True)
        self.system_table.bind("<Double-1>", self._open_selected_system)
        self.system_table.bind("<Return>", self._open_selected_system)
        self._populate_system_table()
        self.status_var.set(
            f"Dashboard | {model.total_systems} accessible systems | "
            f"online={model.online_systems} | attention={model.attention_systems}"
        )

    def _populate_system_table(self) -> None:
        if self._dashboard_model is None or not hasattr(self, "system_table"):
            return
        query_text = self.search_var.get().strip().lower()
        for item_id in self.system_table.get_children():
            self.system_table.delete(item_id)
        for system in self._dashboard_model.systems:
            haystack = " ".join(
                (system.system_id, system.name, system.group, system.status, system.health_status)
            ).lower()
            if query_text and query_text not in haystack:
                continue
            self.system_table.insert(
                "",
                "end",
                iid=system.system_id,
                values=(
                    system.system_id,
                    system.name,
                    system.group,
                    system.status,
                    HEALTH_LABELS.get(system.health_status, system.health_status.title()),
                ),
            )

    def _open_selected_system(self, _event: Any = None) -> None:
        selected = self.system_table.selection() if hasattr(self, "system_table") else ()
        if selected:
            self.show_system_detail(selected[0])

    def show_system_detail(self, system_id: str) -> None:
        if self._closed:
            return
        self._selected_system_id = str(system_id)
        self._generation += 1
        generation = self._generation
        self._show_message(f"Đang tải chi tiết {system_id} từ HUB...")
        self.status_var.set(f"Loading system detail: {system_id}")

        def worker() -> None:
            try:
                detail = self.controller.get_system(system_id)
                self._result_queue.put(("detail", generation, detail))
            except Exception as exc:
                self._result_queue.put(("error", generation, str(exc)))

        threading.Thread(target=worker, name="sda-hub-system-detail", daemon=True).start()

    @staticmethod
    def _list_text(values: Iterable[Any]) -> str:
        items = [str(value) for value in values if value not in (None, "")]
        return "\n".join(f"• {item}" for item in items) if items else "Không khai báo"

    def _text_tab(self, notebook: ttk.Notebook, title: str, value: str) -> None:
        frame = ttk.Frame(notebook, padding=(10, 10))
        text = tk.Text(frame, wrap="word", height=12, borderwidth=0)
        text.insert("1.0", value)
        text.configure(state="disabled")
        text.pack(fill="both", expand=True)
        notebook.add(frame, text=title)

    def _render_system_detail(self, detail: SystemDetailModel) -> None:
        self._clear(self.content)
        row = ttk.Frame(self.content)
        row.pack(fill="x")
        ttk.Button(row, text="← Dashboard", command=self.show_dashboard).pack(side="left")
        ttk.Label(
            row,
            text=f"{detail.icon} {detail.system_id} — {detail.name}".strip(),
            font=("Segoe UI", 18, "bold"),
        ).pack(side="left", padx=12)
        ttk.Label(
            row,
            text=HEALTH_LABELS.get(detail.health_status, detail.health_status.title()),
        ).pack(side="right")

        if detail.description:
            ttk.Label(
                self.content,
                text=detail.description,
                wraplength=820,
                justify="left",
                style="SDAMuted.TLabel",
            ).pack(fill="x", pady=(10, 8))

        info = ttk.LabelFrame(self.content, text="Contract", padding=(12, 8))
        info.pack(fill="x", pady=(4, 10))
        rows = (
            ("ID", detail.system_id),
            ("Version", detail.version or "N/A"),
            ("Type", detail.system_type or "N/A"),
            ("Owner", detail.owner or "N/A"),
            ("Group", detail.group or "N/A"),
            ("Lifecycle", detail.status or "unknown"),
            ("Health", detail.health_status or "unknown"),
            ("Port", detail.port if detail.port is not None else "N/A"),
            ("Path", detail.path or "N/A"),
        )
        for index, (label, value) in enumerate(rows):
            ttk.Label(info, text=f"{label}:", font=("Segoe UI", 9, "bold")).grid(
                row=index // 3,
                column=(index % 3) * 2,
                sticky="w",
                padx=(0, 5),
                pady=3,
            )
            ttk.Label(info, text=str(value)).grid(
                row=index // 3,
                column=(index % 3) * 2 + 1,
                sticky="w",
                padx=(0, 18),
                pady=3,
            )

        notebook = ttk.Notebook(self.content)
        notebook.pack(fill="both", expand=True)
        self._text_tab(notebook, "Dependencies", self._list_text(detail.dependencies))
        self._text_tab(
            notebook,
            "APIs & Subsystems",
            "APIs\n"
            + self._list_text(detail.apis)
            + "\n\nSubsystems\n"
            + self._list_text(detail.subsystems),
        )
        self._text_tab(
            notebook,
            "Events",
            "Publish\n"
            + self._list_text(detail.published_events)
            + "\n\nSubscribe\n"
            + self._list_text(detail.subscribed_events),
        )
        self._text_tab(
            notebook,
            "Security",
            "Permissions\n"
            + self._list_text(detail.permissions)
            + "\n\nRoles\n"
            + self._list_text(detail.roles),
        )
        lifecycle_lines = [f"{key}: {value}" for key, value in detail.lifecycle.items()]
        self._text_tab(notebook, "Lifecycle", self._list_text(lifecycle_lines))
        self.refresh_button.configure(state="normal")
        self.status_var.set(
            f"System {detail.system_id} | lifecycle={detail.status} | "
            f"health={detail.health_status}"
        )

    def _on_destroy(self, event: tk.Event) -> None:
        if event.widget is self.window:
            self._closed = True


def open_workspace(
    parent: Optional[tk.Misc],
    user_data: Optional[dict[str, Any]] = None,
    controller: Optional[HubWorkspaceController] = None,
) -> tk.Misc:
    """Open the unified Phase 11 workspace and return its Tk window."""
    workspace = HubWorkspace(parent, user_data, controller=controller)
    # The Tk widget holds the controller/view object for the full window life.
    workspace.window._sda_hub_workspace = workspace  # type: ignore[attr-defined]
    return workspace.window

