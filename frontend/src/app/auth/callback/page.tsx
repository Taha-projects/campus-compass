"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { supabase } from "@/lib/supabase";
import { useLanguage } from "@/context/LanguageContext";
import BrandLogo from "@/components/BrandLogo";
import ThemeToggle from "@/components/ThemeToggle";

export default function AuthCallback(){
  const [error,setError]=useState("");const [progress,setProgress]=useState(6);const router=useRouter();const {t}=useLanguage();
  useEffect(()=>{if(error)return;const timer=window.setInterval(()=>setProgress(value=>Math.min(92,value+2.4)),70);return()=>window.clearInterval(timer)},[error]);
  useEffect(()=>{let active=true;async function finish(){try{const params=new URLSearchParams(window.location.search);const providerError=params.get("error_description")??params.get("error");if(providerError){setError(/access_denied|cancel/i.test(providerError)?"googleCancelled":"googleProviderError");return}const code=params.get("code");if(code){const {error}=await supabase.auth.exchangeCodeForSession(code);if(error)throw error;}const {data:{user},error:authError}=await supabase.auth.getUser();if(authError||!user)throw authError??new Error("No authenticated user was returned");let {data:profile,error:profileError}=await supabase.from("profiles").select("role").eq("id",user.id).maybeSingle();if(profileError)throw profileError;if(!profile){const {error:insertError}=await supabase.from("profiles").insert({id:user.id,full_name:user.user_metadata?.full_name??user.user_metadata?.name??"",role:"STUDENT"});if(insertError&&insertError.code!=="23505")throw insertError;const result=await supabase.from("profiles").select("role").eq("id",user.id).single();if(result.error)throw result.error;profile=result.data;}if(active)router.replace(profile.role==="STAFF"?"/staff/dashboard":"/student/chat");}catch{if(active)setError("callbackFailed");}}void finish();return()=>{active=false}},[router]);
  return <main className="callback-page"><section className="callback-card"><ThemeToggle/><div className="callback-logo-progress"><BrandLogo/><span className="callback-progress-track" role="progressbar" aria-label={t("loadingAccount")} aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(progress)}><i style={{width:`${progress}%`}}/></span></div>{error&&<div className="callback-error"><p role="alert">{t(error)}</p><a className="btn" href="/login">{t("signIn")}</a></div>}</section></main>
}
