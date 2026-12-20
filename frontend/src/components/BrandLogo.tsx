"use client";

import { useState } from "react";
import { useLanguage } from "@/context/LanguageContext";

export default function BrandLogo({ compact = false }: { compact?: boolean }) {
  const { t } = useLanguage();
  const [imageAvailable, setImageAvailable] = useState(true);
  return <a className={`brand-lockup${compact ? " brand-lockup-compact" : ""}`} href="/" aria-label={t("logoHome")}>
    {imageAvailable ? <img className="brand-image" src="/campus-compass-logo.png" alt="" onError={event => { event.currentTarget.style.display = "none"; setImageAvailable(false); }} /> :
      <svg className="brand-emblem" viewBox="0 0 48 48" role="img" aria-label={t("logoEmblem")}>
        <circle cx="24" cy="24" r="21" fill="#E8F3E8" stroke="#14532D" strokeWidth="2.5" />
        <path d="M29 9a15 15 0 1 0 9 25" fill="none" stroke="#14532D" strokeWidth="5" strokeLinecap="round" />
        <path d="m23 28 4-14 4 10 10 3-14 4-5 9z" fill="#65A30D" stroke="#2E8B3C" strokeWidth="1" strokeLinejoin="round" />
        <path d="M18 12h12l4 4H14zM20 12v-3h8v3" fill="#14532D" />
      </svg>}
    {!imageAvailable && !compact && <span className="brand-wordmark"><strong>Campus Compass</strong><small>{t("footerTagline")}</small></span>}
  </a>;
}
