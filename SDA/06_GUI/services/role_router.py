from __future__ import annotations

import importlib


ROLE_MODULES = {
    "super_admin":
        "dashboards.super_admin.page",

    "system_admin":
        "dashboards.system_admin.page",

    "security_admin":
        "dashboards.security_admin.page",

    "dba":
        "dashboards.dba.page",

    "operations_manager":
        "dashboards.operations_manager.page",

    "team_leader":
        "dashboards.team_leader.page",

    "analyst":
        "dashboards.analyst.page",

    "operator":
        "dashboards.operator.page",

    "user":
        "dashboards.user.page",

    "guest":
        "dashboards.guest.page",
}


def normalize_role(role):

    return str(
        role or ""
    ).strip().lower()


def is_valid_role(role):

    return normalize_role(
        role
    ) in ROLE_MODULES


def open_role_page(
    parent,
    user_data
):

    role = normalize_role(
        user_data.get("role")
    )

    if not role:

        raise ValueError(
            "Account không có Role."
        )

    module_name = ROLE_MODULES.get(
        role
    )

    if not module_name:

        raise PermissionError(
            f"Role không được phép: {role}"
        )

    # Phase 11: all valid roles enter one HUB-backed workspace.  The HUB API
    # remains responsible for RBAC filtering, so the GUI does not duplicate a
    # system/permission matrix.  Keep the former role pages as a fail-safe to
    # preserve the established login path if the control-plane UI cannot load.
    try:
        workspace_module = importlib.import_module(
            "hub_ui.workspace"
        )

        return workspace_module.open_workspace(
            parent,
            user_data
        )

    except Exception as workspace_error:

        print(
            "[WARN] HUB workspace unavailable; "
            f"using legacy role page: {workspace_error}"
        )

    module = importlib.import_module(
        module_name
    )

    if not hasattr(
        module,
        "open_page"
    ):

        raise AttributeError(
            f"{module_name} thiếu open_page()."
        )

    return module.open_page(
        parent,
        user_data
    )
