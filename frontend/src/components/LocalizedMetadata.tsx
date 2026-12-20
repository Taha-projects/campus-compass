"use client";

import { useEffect } from "react";
import { useLanguage } from "@/context/LanguageContext";

export default function LocalizedMetadata() {
  const { t, language } = useLanguage();
  useEffect(() => {
    document.documentElement.lang = ({ English: "en", Hindi: "hi", Marathi: "mr", Gujarati: "gu", Tamil: "ta" } as const)[language];
    document.title = t("metadataTitle");
    let description = document.querySelector<HTMLMetaElement>('meta[name="description"]');
    if (!description) {
      description = document.createElement("meta");
      description.name = "description";
      document.head.appendChild(description);
    }
    description.content = t("metadataDescription");
  }, [language, t]);
  return null;
}
