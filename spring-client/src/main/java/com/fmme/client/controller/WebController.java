package com.fmme.client.controller;

import com.fmme.client.dto.EmotionForm;
import com.fmme.client.service.EmotionService;
import jakarta.validation.Valid;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PostMapping;

@Controller
public class WebController {
    private final EmotionService emotionService;

    public WebController(EmotionService emotionService) {
        this.emotionService = emotionService;
    }

    @GetMapping("/")
    public String index(Model model) {
        model.addAttribute("emotionForm", new EmotionForm("", 0));
        model.addAttribute("emotions", emotionService.getEmotions());
        return "index";
    }

    @PostMapping("/emotions")
    public String createEmotion(
            @Valid @ModelAttribute("emotionForm") EmotionForm emotionForm,
            BindingResult bindingResult,
            Model model
    ) {
        if (bindingResult.hasErrors()) {
            model.addAttribute("emotions", emotionService.getEmotions());
            return "index";
        }

        emotionService.createEmotion(emotionForm);
        return "redirect:/";
    }
}
