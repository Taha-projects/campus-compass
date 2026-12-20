"use client";

import { useEffect, useRef, useState } from "react";
import { Mic, MicOff, Volume2, VolumeX } from "lucide-react";
import { Language } from "@/context/LanguageContext";
import { useLanguage } from "@/context/LanguageContext";

const locale: Record<Language, string> = { English: "en-IN", Hindi: "hi-IN", Marathi: "mr-IN", Gujarati: "gu-IN", Tamil: "ta-IN" };
type RecognitionResult = { isFinal: boolean; 0: { transcript: string } };
type RecognitionLike = { lang: string; continuous: boolean; interimResults: boolean; onresult: ((event: { results: ArrayLike<RecognitionResult> }) => void) | null; onend: (() => void) | null; onerror: (() => void) | null; start: () => void; stop: () => void };
type Props = { language: Language; onFinalTranscript: (text: string) => void };

export default function VoiceAssistantControls({ language, onFinalTranscript }: Props) {
  const { t } = useLanguage();
  const [listening, setListening] = useState(false);
  const [unsupported, setUnsupported] = useState(false);
  const recognition = useRef<RecognitionLike | null>(null);
  const transcript = useRef("");
  useEffect(() => () => recognition.current?.stop(), []);
  function toggleMic() {
    if (listening) { recognition.current?.stop(); setListening(false); return; }
    const speechWindow = window as Window & { SpeechRecognition?: new () => RecognitionLike; webkitSpeechRecognition?: new () => RecognitionLike };
    const Recognition = speechWindow.SpeechRecognition ?? speechWindow.webkitSpeechRecognition;
    if (!Recognition) { setUnsupported(true); return; }
    const instance = new Recognition();
    instance.lang = locale[language]; instance.continuous = false; instance.interimResults = true; transcript.current = "";
    instance.onresult = event => { let final = ""; for (let i = 0; i < event.results.length; i++) { if (event.results[i].isFinal) final += event.results[i][0].transcript; } transcript.current = final.trim(); };
    instance.onerror = () => setListening(false);
    instance.onend = () => { setListening(false); if (transcript.current) onFinalTranscript(transcript.current); };
    recognition.current = instance; setUnsupported(false); setListening(true); instance.start();
  }
  return <div className="voice-controls">
    <button className={`voice-mic${listening ? " is-listening" : ""}`} type="button" onClick={toggleMic} aria-label={listening ? t("stopListening") : t("startListening")} title={unsupported ? t("voiceUnsupported") : listening ? t("listeningNow") : t("startListening")}><span className="voice-pulse" />{listening ? <MicOff size={18}/> : <Mic size={18}/>}</button>
  </div>;
}

export function AutoSpeakToggle({ enabled, onChange }: { enabled: boolean; onChange: (value: boolean) => void }) {
  const { t } = useLanguage();
  return <label className="auto-speak-toggle"><input type="checkbox" checked={enabled} onChange={event => onChange(event.target.checked)}/>{enabled ? <Volume2 size={16}/> : <VolumeX size={16}/>}<span>{t("autoSpeak")}</span></label>;
}

export function VoiceReplyButton({ text, language, autoSpeak = false }: { text: string; language: Language; autoSpeak?: boolean }) {
  const { t } = useLanguage();
  const [speaking, setSpeaking] = useState(false);
  const cleanText = (value: string) => value.replace(/\[[^\]]+\]/g, "").replace(/[*_`>#|]/g, " ").replace(/https?:\/\/\S+/g, "").replace(/\s+/g, " ").trim();
  function speak() {
    if (typeof window === "undefined" || !window.speechSynthesis) return;
    if (speaking) { window.speechSynthesis.cancel(); setSpeaking(false); return; }
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(cleanText(text));
    utterance.lang = locale[language];
    const prefix = locale[language].toLowerCase().split("-")[0];
    utterance.voice = window.speechSynthesis.getVoices().find(voice => voice.lang.toLowerCase().startsWith(prefix)) ?? null;
    utterance.onend = () => setSpeaking(false); utterance.onerror = () => setSpeaking(false);
    setSpeaking(true); window.speechSynthesis.speak(utterance);
  }
  useEffect(() => { if (autoSpeak && text) speak(); return () => { if (autoSpeak) window.speechSynthesis?.cancel(); }; }, [text, language, autoSpeak]);
  return <button type="button" className="voice-reply" onClick={speak} aria-label={speaking ? t("stopReading") : t("listenReply")}>{speaking ? <VolumeX size={15}/> : <Volume2 size={15}/>}<span>{speaking ? t("stopReading") : t("listenReply")}</span></button>;
}
