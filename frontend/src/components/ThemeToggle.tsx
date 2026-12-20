"use client";

import { useState } from "react";
import { Moon, Sun } from "lucide-react";
import { useLanguage } from "@/context/LanguageContext";
import { useTheme } from "@/context/ThemeContext";

export default function ThemeToggle() {
  const { theme, toggleTheme } = useTheme();
  const { t } = useLanguage();
  const [squashing, setSquashing] = useState(false);
  function change() {
    setSquashing(true);
    toggleTheme();
    window.setTimeout(() => setSquashing(false), 330);
  }
  const dark = theme === "dark";
  return <button className={`theme-toggle${squashing ? " is-squashing" : ""}`} onClick={change} type="button" aria-label={dark ? t("switchToLight") : t("switchToDark")} title={dark ? t("switchToLight") : t("switchToDark")} aria-pressed={dark}>
    <span className="theme-toggle-track"><span className="theme-toggle-knob">{dark ? <Moon size={14} /> : <Sun size={14} />}</span></span>
  </button>;
}
