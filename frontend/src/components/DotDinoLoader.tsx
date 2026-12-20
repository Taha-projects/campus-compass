"use client";

import { PointerEvent, useEffect, useRef, useState } from "react";
import { useLanguage } from "@/context/LanguageContext";

type Props = { label?: string };
type Brick = { x: number; y: number; alive: boolean };

const WIDTH = 42;
const HEIGHT = 12;
const PADDLE_WIDTH = 7;
const INITIAL_BRICKS: Brick[] = Array.from({ length: 18 }, (_, index) => ({
  x: 2 + (index % 6) * 7,
  y: 1 + Math.floor(index / 6),
  alive: true,
}));

export default function DotDinoLoader({ label }: Props) {
  const { t } = useLanguage();
  const [score, setScore] = useState(0);
  const [previous, setPrevious] = useState(0);
  const [bricks, setBricks] = useState(INITIAL_BRICKS);
  const [ball, setBall] = useState({ x: 20, y: 7 });
  const [paddle, setPaddle] = useState(17);
  const ballRef = useRef({ x: 20, y: 7, dx: 1, dy: -1 });
  const paddleRef = useRef(17);
  const bricksRef = useRef(INITIAL_BRICKS);
  const scoreRef = useRef(0);

  useEffect(() => {
    const key = `eduassist-breaker-previous:${window.location.pathname}`;
    setPrevious(Number(sessionStorage.getItem(key) ?? 0));
    const timer = window.setInterval(() => {
      const next = { ...ballRef.current };
      next.x += next.dx;
      next.y += next.dy;
      if (next.x <= 0 || next.x >= WIDTH - 1) next.dx *= -1;
      if (next.y <= 0) { next.y = 0; next.dy = 1; }

      const paddleY = HEIGHT - 2;
      if (next.dy > 0 && next.y >= paddleY && next.y <= paddleY + 1 &&
          next.x >= paddleRef.current && next.x < paddleRef.current + PADDLE_WIDTH) {
        next.y = paddleY - 1;
        next.dy = -1;
        next.dx = next.x < paddleRef.current + PADDLE_WIDTH / 2 ? -1 : 1;
      }

      const hit = bricksRef.current.findIndex(brick => brick.alive && brick.x <= next.x && next.x < brick.x + 5 && brick.y === next.y);
      if (hit >= 0) {
        const updated = bricksRef.current.map((brick, index) => index === hit ? { ...brick, alive: false } : brick);
        bricksRef.current = updated;
        setBricks(updated);
        scoreRef.current += 1;
        setScore(scoreRef.current);
        next.dy *= -1;
      }

      if (next.y >= HEIGHT - 1) {
        next.x = Math.floor(WIDTH / 2);
        next.y = HEIGHT - 4;
        next.dx = next.dx > 0 ? -1 : 1;
        next.dy = -1;
      }
      if (bricksRef.current.every(brick => !brick.alive)) {
        const reset = INITIAL_BRICKS.map(brick => ({ ...brick, alive: true }));
        bricksRef.current = reset;
        setBricks(reset);
      }
      ballRef.current = next;
      setBall({ x: next.x, y: next.y });
    }, 100);

    return () => {
      window.clearInterval(timer);
      sessionStorage.setItem(key, String(scoreRef.current));
    };
  }, []);

  function movePaddle(event: PointerEvent<HTMLDivElement>) {
    const rect = event.currentTarget.getBoundingClientRect();
    const cellWidth = rect.width / WIDTH;
    const next = Math.max(0, Math.min(WIDTH - PADDLE_WIDTH, Math.floor((event.clientX - rect.left) / cellWidth) - Math.floor(PADDLE_WIDTH / 2)));
    paddleRef.current = next;
    setPaddle(next);
  }

  const canvas = Array.from({ length: HEIGHT }, (_, y) => {
    const line = Array(WIDTH).fill(" ");
    for (const brick of bricks) {
      if (brick.alive && brick.y === y) "[•••]".split("").forEach((char, offset) => { line[brick.x + offset] = char; });
    }
    if (ball.y === y) line[ball.x] = "o";
    if (y === HEIGHT - 1) "======".split("").forEach((char, offset) => { line[paddle + offset] = char; });
    return line.join("");
  }).join("\n");

  return <div className="card dino-loader" aria-live="polite">
    <p className="muted" style={{ marginTop: 0 }}>{label ?? t("thinking")}</p>
    <div className="dino-canvas" onPointerMove={movePaddle} role="img" aria-label={t("brickBreakerAria")}>
      <pre aria-hidden="true">{canvas}</pre>
    </div>
    <div className="dino-scores"><span>{t("currentScore")} <strong>{score}</strong></span><span>{t("previousScore")} <strong>{previous}</strong></span></div>
    <small className="muted">{t("movePaddle")}</small>
  </div>;
}
