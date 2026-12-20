"use client";

import { FormEvent, useEffect, useRef, useState } from "react";
import { ArrowUpRight, BookOpenCheck, CheckCircle2, FileText, Landmark, Send, ShieldCheck, Trash2 } from "lucide-react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import StudentNav from "@/components/student-nav";
import DotDinoLoader from "@/components/DotDinoLoader";
import HoldToConfirmButton from "@/components/HoldToConfirmButton";
import VoiceAssistantControls, { AutoSpeakToggle, VoiceReplyButton } from "@/components/VoiceAssistantControls";
import { COLLEGES } from "@/lib/colleges";
import { api } from "@/lib/api";
import { supabase } from "@/lib/supabase";
import { useLanguage } from "@/context/LanguageContext";

type Source = { title: string; college_name?: string; used_general_fallback?: boolean; page_number: number; excerpt: string };
type Message = { question: string; answer: string; needs_escalation: boolean; sources: Source[]; groundedness_verified?: boolean; ungrounded_numbers?: string[] };
export default function Chat() {
  const { language, setLanguage, t } = useLanguage();
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [userId, setUserId] = useState("");
  const [hydrated, setHydrated] = useState(false);
  const [selectedColleges, setSelectedColleges] = useState<string[]>([]);
  const [autoSpeak, setAutoSpeak] = useState(false);
  const feed = useRef<HTMLElement>(null);
  const router = useRouter();
  useEffect(() => {
    let active = true;
    supabase.auth.getUser().then(({ data, error: authError }) => {
      if (authError || !data.user) { router.replace("/login"); return; }
      if (!active) return;
      const id = data.user.id;
      setUserId(id);
      const queryCollege = new URLSearchParams(window.location.search).get("college");
      const validQueryCollege = COLLEGES.find(college => college.name === queryCollege)?.name;
      if (validQueryCollege) setSelectedColleges([validQueryCollege]);
      try {
        const saved = sessionStorage.getItem(`eduassist-chat:${id}`);
        if (saved) {
          const state = JSON.parse(saved) as { messages?: Message[]; language?: typeof language; selectedColleges?: string[] };
          setMessages(Array.isArray(state.messages) ? state.messages : []);
          if (state.language) setLanguage(state.language);
          if (!validQueryCollege && Array.isArray(state.selectedColleges)) setSelectedColleges(state.selectedColleges.filter(name => COLLEGES.some(college => college.name === name)).slice(0, 3));
        }
      } catch { sessionStorage.removeItem(`eduassist-chat:${id}`); }
      setHydrated(true);
    });
    return () => { active = false; };
  }, [router, setLanguage]);
  useEffect(() => { if (hydrated && userId) sessionStorage.setItem(`eduassist-chat:${userId}`, JSON.stringify({ messages, language, selectedColleges })); }, [hydrated, userId, messages, language, selectedColleges]);
  useEffect(() => { if (feed.current) feed.current.scrollTop = feed.current.scrollHeight; }, [messages, busy]);

  async function send(event?: FormEvent, override?: string) {
    event?.preventDefault();
    const value = (override ?? question).trim();
    if (!value || busy) return;
    setQuestion(""); setBusy(true); setError("");
    try {
      const answer = await api<Omit<Message, "question">>("/chat", { method: "POST", body: JSON.stringify({ message: value, language, selected_colleges: selectedColleges }) });
      setMessages(current => [...current, { question: value, ...answer }]);
    } catch { setError("sendFailed"); setQuestion(value); }
    finally { setBusy(false); }
  }
  function clear() { setMessages([]); if (userId) sessionStorage.removeItem(`eduassist-chat:${userId}`); }
  function toggleCollege(name: string) { if (!name) { setSelectedColleges([]); return; } setSelectedColleges(current => { if (current.includes(name)) return current.filter(item => item !== name); if (current.length >= 3) { setError("compareLimit"); return current; } setError(""); return [...current, name]; }); }

  const starterKeys = selectedColleges.length > 1 ? ["compareCollegeFees", "compareCollegeScholarships", "promptSemesters", "promptHonours"] : ["promptFees", "promptSemesters", "promptHonours", "promptWaiver"];

  const topics = [
    { icon: BookOpenCheck, title: t("quickHonours"), prompt: "promptHonours" },
    { icon: Landmark, title: t(selectedColleges.length > 1 ? "compareCollegeFees" : "quickFees"), prompt: selectedColleges.length > 1 ? "compareCollegeFees" : "promptFees" },
    { icon: FileText, title: t("quickSyllabus"), prompt: "promptSemesters" },
    { icon: CheckCircle2, title: t(selectedColleges.length > 1 ? "compareCollegeScholarships" : "quickProcedures"), prompt: selectedColleges.length > 1 ? "compareCollegeScholarships" : "promptWaiver" },
  ];
  const languages = [["English", "English"], ["Hindi", "हिन्दी"], ["Marathi", "मराठी"], ["Gujarati", "ગુજરાતી"], ["Tamil", "தமிழ்"]];
  const collegeSelector = <div className="college-selector"><div className="college-selector-heading"><strong>{t("selectColleges")}</strong>{selectedColleges.length>1&&<span className="badge">{t("compareMode")} · {t("compareSelected").replace("{count}",String(selectedColleges.length))}</span>}{selectedColleges.length===1&&<span className="badge">{t("focusedCollege")}</span>}</div><div className="college-pills"><button type="button" className={`college-pill${selectedColleges.length===0?" is-selected":""}`} onClick={()=>toggleCollege("")}>{t("allColleges")}</button>{COLLEGES.map(college=><button type="button" key={college.name} className={`college-pill${selectedColleges.includes(college.name)?" is-selected":""}`} aria-pressed={selectedColleges.includes(college.name)} onClick={()=>toggleCollege(college.name)}>{college.name}</button>)}</div></div>;

  return <main className="page wide-page chat-page chat-viewport">
    <StudentNav />
    <div className="chat-page-heading"><div><p className="eyebrow">{t("studentWorkspace")}</p><h1>{t("assistantTitle")}</h1></div><HoldToConfirmButton disabled={!messages.length} holdLabel={t("holdToClear")} onConfirm={clear}><Trash2 size={16}/>{t("clearChat")}</HoldToConfirmButton></div>
    <div className="chat-workspace">
      <aside className="chat-sidebar card">
        <div className="explorer-heading"><span className="feature-icon"><BookOpenCheck size={19}/></span><div><h2>{t("quickExplorer")}</h2><p className="muted">{t("quickExplorerHint")}</p></div></div>
        <div className="quick-topics">{topics.map(({ icon: Icon, title, prompt }) => <button type="button" className="quick-topic" key={prompt} onClick={() => setQuestion(t(prompt))}><Icon size={18}/><span>{title}</span><ArrowUpRight size={15}/></button>)}</div>
        <div className="chat-sidebar-controls"><label className="label" htmlFor="answer-language">{t("answerLanguage")}</label><select className="field" id="answer-language" value={language} onChange={event => setLanguage(event.target.value as typeof language)}>{languages.map(([value, label]) => <option key={value} value={value}>{label}</option>)}</select><span className="grounding-pill"><ShieldCheck size={16}/>{t("groundingActive")}</span><p className="muted grounding-note">{t("groundingStatus")}</p></div>
      </aside>

      <section className="chat-panel card">
        <div className="chat-panel-header">{collegeSelector}<AutoSpeakToggle enabled={autoSpeak} onChange={setAutoSpeak}/></div>
        <section className="chat-feed" ref={feed} aria-live="polite">
          {messages.length === 0 && <div className="chat-welcome"><span className="feature-icon"><BookOpenCheck size={22}/></span><h2>{t("starterHeading")}</h2><p className="muted">{t("starterIntro")}</p><div className="starter-grid">{starterKeys.map(key => <button className="btn btn-secondary" key={key} onClick={() => setQuestion(t(key))}>{t(key)}</button>)}</div></div>}
          {messages.map((message, index) => <article className="message-pair" key={`${index}-${message.question.slice(0, 20)}`}>
            <div className="student-message"><strong>{t("you")}</strong><p>{message.question}</p></div>
            <div className="assistant-message"><div className="assistant-message-heading"><strong>Campus Compass</strong><div className="assistant-message-tools">{message.groundedness_verified === true && <span className="groundedness-badge groundedness-badge-ok">✓ {language === "Hindi" ? "स्रोत से सत्यापित" : language === "Marathi" ? "स्रोतावरून पडताळले" : language === "Gujarati" ? "સ્રોતથી ચકાસેલું" : language === "Tamil" ? "ஆதாரத்திலிருந்து சரிபார்க்கப்பட்டது" : "Verified from Source"}</span>}{message.groundedness_verified === false && <span className="groundedness-badge groundedness-badge-warning">{language === "Hindi" ? "स्रोत या संख्या की जाँच आवश्यक" : language === "Marathi" ? "संदर्भ किंवा संख्येची तपासणी आवश्यक" : language === "Gujarati" ? "સંદર્ભ અથવા આંકડાની તપાસ જરૂરી" : language === "Tamil" ? "மேற்கோள் அல்லது எண்ணைச் சரிபார்க்கவும்" : "Citation or number needs review"}</span>}<VoiceReplyButton text={message.answer} language={language} autoSpeak={autoSpeak && index===messages.length-1}/></div></div><p className="assistant-answer">{message.answer}</p>
              {message.needs_escalation && <div className="escalation-block"><p>{t("escalationNotice")}</p><Link className="btn btn-secondary" href={`/student/support?subject=${encodeURIComponent(t("followUpSubject"))}&description=${encodeURIComponent(message.question)}`}>{t("raiseTicket")}</Link></div>}
              {!!message.sources?.length && <div className="source-list"><strong>{t("sources")}</strong>{message.sources.map((source, sourceIndex) => <details className="source-detail" key={`${source.title}-${source.page_number}-${sourceIndex}`}><summary>{source.college_name&&`${source.college_name} · `}{source.title} · {t("pageLabel")} {source.page_number}</summary>{source.used_general_fallback&&<p className="muted">{t("generalFallbackNote")}</p>}<p>{source.excerpt}</p></details>)}</div>}
            </div>
          </article>)}
          {busy && <DotDinoLoader label={t("thinking")}/>}
        </section>
        {error && <p role="alert" className="chat-error">{t(error)}</p>}
        <form className="chat-composer" onSubmit={send}><textarea rows={2} value={question} onChange={event => setQuestion(event.target.value)} placeholder={t("askQuestion")} maxLength={1500} aria-label={t("askQuestion")} onKeyDown={event => { if (event.key === "Enter" && !event.shiftKey) { event.preventDefault(); event.currentTarget.form?.requestSubmit(); } }}/><VoiceAssistantControls language={language} onFinalTranscript={text=>{setQuestion(text);void send(undefined,text)}}/><button className="btn composer-send" disabled={busy || !question.trim()} aria-label={busy ? t("thinking") : t("send")}><Send size={18}/>{busy ? t("thinking") : t("send")}</button></form>
      </section>
    </div>
  </main>;
}
