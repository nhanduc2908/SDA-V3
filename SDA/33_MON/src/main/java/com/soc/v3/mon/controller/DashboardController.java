package com.soc.v3.mon.controller;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;

@Controller
@RequestMapping("/dashboard")
public class DashboardController {
    
    @GetMapping
    public String dashboard(Model model) {
        model.addAttribute("title", "Monitoring Dashboard");
        model.addAttribute("version", "1.0.0");
        return "dashboard";
    }
}
