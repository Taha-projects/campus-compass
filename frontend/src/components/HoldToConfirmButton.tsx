"use client";

import { PointerEvent, ReactNode, useEffect, useRef, useState } from "react";

type Props = { children: ReactNode; holdLabel: string; onConfirm: () => void; className?: string; duration?: number; disabled?: boolean };
export default function HoldToConfirmButton({ children, holdLabel, onConfirm, className = "btn btn-secondary", duration = 1200, disabled }: Props) {
  const [holding, setHolding] = useState(false);
  const [progress, setProgress] = useState(0);
  const frame = useRef<number | null>(null);
  const started = useRef(0);
  const done = useRef(false);
  const confirmRef = useRef(onConfirm);
  useEffect(() => { confirmRef.current = onConfirm; }, [onConfirm]);
  useEffect(() => () => { if (frame.current !== null) cancelAnimationFrame(frame.current); }, []);
  function stop() {
    if (frame.current !== null) cancelAnimationFrame(frame.current);
    frame.current = null;
    setHolding(false);
    if (!done.current) setProgress(0);
    done.current = false;
  }
  function tick(now: number) {
    const amount = Math.min(1, (now - started.current) / duration);
    setProgress(amount);
    if (amount >= 1) {
      done.current = true;
      frame.current = null;
      setHolding(false);
      setProgress(0);
      confirmRef.current();
      return;
    }
    frame.current = requestAnimationFrame(tick);
  }
  function start(event: PointerEvent<HTMLButtonElement>) {
    if (disabled || holding) return;
    event.currentTarget.setPointerCapture(event.pointerId);
    done.current = false;
    started.current = performance.now();
    setProgress(0);
    setHolding(true);
    frame.current = requestAnimationFrame(tick);
  }
  return <button type="button" className={`${className} hold-button${holding ? " is-holding" : ""}`} style={{ "--hold-progress": `${progress * 100}%` } as React.CSSProperties} disabled={disabled} onPointerDown={start} onPointerUp={stop} onPointerCancel={stop} onLostPointerCapture={stop} aria-label={holding ? holdLabel : undefined}>
    <span className="hold-fill" aria-hidden="true" />
    <span className="hold-label">{holding ? holdLabel : children}</span>
  </button>;
}
