"use client";

import Link from "next/link";
import { MouseEvent, ReactNode, useRef } from "react";

type Props = {
  children: ReactNode;
  href?: string;
  className?: string;
  onClick?: () => void;
  type?: "button" | "submit" | "reset";
  disabled?: boolean;
  loading?: boolean;
  progress?: number;
  loadingLabel?: string;
};

export default function MagneticButton({ children, href, className = "btn", onClick, type = "button", disabled, loading = false, progress = 0, loadingLabel = "Authenticating…" }: Props) {
  const frame = useRef<number | null>(null);
  const node = useRef<HTMLElement | null>(null);
  function move(event: MouseEvent<HTMLElement>) {
    if (!node.current || loading) return;
    const rect = node.current.getBoundingClientRect();
    const x = (event.clientX - (rect.left + rect.width / 2)) * 0.25;
    const y = (event.clientY - (rect.top + rect.height / 2)) * 0.25;
    if (frame.current !== null) cancelAnimationFrame(frame.current);
    frame.current = requestAnimationFrame(() => node.current?.style.setProperty("--magnetic-transform", `translate(${x}px, ${y}px)`));
  }
  function leave() {
    if (frame.current !== null) cancelAnimationFrame(frame.current);
    if (node.current) node.current.style.setProperty("--magnetic-transform", "translate(0, 0)");
  }
  const content = loading ? <span className="auth-progress-content"><span className="auth-progress-label">{loadingLabel}</span><span className="auth-progress-track"><i style={{ width: `${Math.max(8, Math.min(100, progress))}%` }} /></span></span> : children;
  if (href) return <Link href={href} className={`${className} magnetic-button`} ref={element => { node.current = element; }} onMouseMove={move} onMouseLeave={leave}>{content}</Link>;
  return <button ref={element => { node.current = element; }} className={`${className} magnetic-button${loading ? " is-authenticating" : ""}`} onMouseMove={move} onMouseLeave={leave} onClick={onClick} type={type} disabled={disabled || loading} aria-busy={loading}>{content}</button>;
}
