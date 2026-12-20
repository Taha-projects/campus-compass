"use client";

import Link from "next/link";
import { ReactNode, useLayoutEffect, useRef } from "react";

export type SlidingTab = { value: string; label: string; href?: string; icon?: ReactNode };
type Props = { items: SlidingTab[]; active: string; onChange?: (value: string) => void; ariaLabel: string };
type Position = { left: number; width: number };
const previousTabPositions = new Map<string, Position>();

export default function SlidingTabs({ items, active, onChange, ariaLabel }: Props) {
  const index = Math.max(0, items.findIndex(item => item.value === active));
  const groupKey = items.map(item => item.value).join("|");
  const labelSignature = items.map(item => item.label).join("|");
  const nav = useRef<HTMLElement>(null);
  const frame = useRef<number | null>(null);
  const lastPosition = useRef<Position | null>(null);
  useLayoutEffect(() => {
    const element = nav.current;
    const glide = element?.querySelector<HTMLElement>(".sliding-tab-glide");
    const tabs = element?.querySelectorAll<HTMLElement>(".sliding-tab");
    const target = tabs?.[index];
    if (!element || !glide || !target) return;
    if (element.scrollWidth > element.clientWidth) target.scrollIntoView({ behavior: "smooth", block: "nearest", inline: "nearest" });
    const destination = { left: target.offsetLeft, width: target.offsetWidth };
    const previous = previousTabPositions.get(groupKey) ?? lastPosition.current;
    if (previous) {
      glide.style.left = `${previous.left}px`;
      glide.style.width = `${previous.width}px`;
      frame.current = requestAnimationFrame(() => {
        glide.style.left = `${destination.left}px`;
        glide.style.width = `${destination.width}px`;
      });
    } else {
      glide.style.left = `${destination.left}px`;
      glide.style.width = `${destination.width}px`;
    }
    lastPosition.current = destination;
    return () => {
      if (frame.current !== null) cancelAnimationFrame(frame.current);
      const selected = element.querySelector<HTMLElement>(".sliding-tab.is-active");
      const current = lastPosition.current ?? (selected ? { left: selected.offsetLeft, width: selected.offsetWidth } : null);
      if (current) previousTabPositions.set(groupKey, current);
    };
  }, [groupKey, index, labelSignature]);
  return <nav ref={nav} className="sliding-tabs" aria-label={ariaLabel} style={{ "--tab-count": items.length, "--active-tab": index } as React.CSSProperties}>
    <span className="sliding-tab-glide" aria-hidden="true" />
    {items.map(item => {
      const selected = item.value === active;
      const classes = `sliding-tab${selected ? " is-active" : ""}`;
      const content = <>{item.icon}{item.label}</>;
      return item.href ? <Link key={item.value} href={item.href} className={classes} aria-current={selected ? "page" : undefined}>{content}</Link> : <button key={item.value} type="button" className={classes} aria-current={selected ? "page" : undefined} onClick={() => onChange?.(item.value)}>{content}</button>;
    })}
  </nav>;
}
