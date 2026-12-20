"use client";

import { FormEvent, useMemo, useState } from "react";
import { LocateFixed, MapPin, Navigation, Search } from "lucide-react";
import StudentNav from "@/components/student-nav";
import { useLanguage } from "@/context/LanguageContext";
import { api } from "@/lib/api";
import { COLLEGES, MUMBAI_LOCALITIES } from "@/lib/colleges";

type Origin = { label: string; latitude: number; longitude: number };
const radians = (degrees: number) => degrees * Math.PI / 180;
function haversine(a: Origin, b: { latitude: number; longitude: number }) { const dLat = radians(b.latitude-a.latitude); const dLon = radians(b.longitude-a.longitude); const x = Math.sin(dLat/2)**2 + Math.cos(radians(a.latitude))*Math.cos(radians(b.latitude))*Math.sin(dLon/2)**2; return 6371 * 2 * Math.atan2(Math.sqrt(x), Math.sqrt(1-x)); }
export default function DistanceFinder() {
  const { t } = useLanguage();
  const [locality, setLocality] = useState<string>(MUMBAI_LOCALITIES[0][0]);
  const [address, setAddress] = useState("");
  const [origin, setOrigin] = useState<Origin | null>(null);
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);
  const selected = useMemo<Origin>(() => { const row = MUMBAI_LOCALITIES.find(item => item[0] === locality) ?? MUMBAI_LOCALITIES[0]; return origin ?? { label: row[0], latitude: row[1], longitude: row[2] }; }, [locality, origin]);
  const ranked = useMemo(() => COLLEGES.map(college => { const km = haversine(selected, college); const road = km * 1.28; const railKm = road * 0.72; const walkKm = road * 0.28; const minutes = Math.max(15, Math.round(12 + (railKm / 35) * 60 + (walkKm / 4.5) * 60)); return { ...college, km, road, minutes }; }).sort((a,b) => a.km-b.km), [selected]);
  async function findAddress(event: FormEvent) { event.preventDefault(); if (!address.trim()) return; setBusy(true); setMessage(""); try { const result=await api<Origin>(`/geocode?address=${encodeURIComponent(address)}`); setOrigin(result); } catch { setMessage(t("addressNotFound")); } finally { setBusy(false); } }
  function useGps() { setMessage(""); if (!navigator.geolocation) { setMessage(t("gpsUnavailable")); return; } setBusy(true); navigator.geolocation.getCurrentPosition(position => { setOrigin({ label: t("currentLocation"), latitude: position.coords.latitude, longitude: position.coords.longitude }); setBusy(false); }, () => { setMessage(t("gpsDenied")); setBusy(false); }, { enableHighAccuracy: true, timeout: 12000, maximumAge: 60000 }); }
  return <main className="page wide-page"><StudentNav/><h1>{t("distanceTitle")}</h1><p className="muted">{t("distanceIntro")}</p>
    <section className="card distance-controls"><label className="label" htmlFor="locality">{t("chooseLocality")}</label><select id="locality" className="field" value={locality} onChange={event=>{setLocality(event.target.value);setOrigin(null);setMessage("")}}>{MUMBAI_LOCALITIES.map(([name])=><option key={name}>{name}</option>)}</select>
      <form className="distance-address" onSubmit={findAddress}><label className="label" htmlFor="custom-address">{t("customAddress")}</label><div className="distance-address-row"><input id="custom-address" className="field" value={address} onChange={event=>setAddress(event.target.value)} placeholder={t("customAddress")}/><button className="btn btn-secondary" disabled={busy||!address.trim()}><Search size={16}/>{t("findAddress")}</button></div></form>
      <button type="button" className="btn btn-secondary" onClick={useGps} disabled={busy}><LocateFixed size={17}/>{busy?t("gpsLoading"):t("useGps")}</button>{message&&<p role="alert" className="distance-error">{message}</p>}<p className="muted distance-origin"><MapPin size={15}/>{selected.label} · {selected.latitude.toFixed(4)}, {selected.longitude.toFixed(4)}</p>
    </section>
    <p className="muted distance-note">{t("distanceEstimateNote")}</p>
    <section className="distance-results">{ranked.map((college,index)=>{const directions = `https://www.google.com/maps/dir/?api=1&origin=${selected.latitude},${selected.longitude}&destination=${college.latitude},${college.longitude}`;return <article className="card distance-card" key={college.name}><div className="distance-card-heading"><div><div className="distance-title-row"><h2>{college.name}</h2>{index===0&&<span className="badge nearest-badge">{t("nearestCollege")}</span>}</div><p className="muted">{college.address}</p><span className="badge"><MapPin size={13}/>{t("nearestStation")}: {college.station}</span></div><Navigation className="distance-icon" size={22}/></div><div className="distance-metrics"><div><strong>{college.km.toFixed(1)} km</strong><span>{t("distanceKm")}</span></div><div><strong>{college.road.toFixed(1)} km</strong><span>{t("roadDistance")}</span></div><div><strong>{college.minutes} min</strong><span>{t("commuteTime")}</span></div></div><div className="distance-actions"><a className="btn btn-secondary" href={directions} target="_blank" rel="noreferrer">{t("directions")} ↗</a><a className="btn" href={`/student/chat?college=${encodeURIComponent(college.name)}`}>{t("askCollege")}</a></div></article>})}</section>
  </main>;
}
