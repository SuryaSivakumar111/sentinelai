import { useEffect, useRef, useCallback, memo } from 'react';
import { motion } from 'framer-motion';

/* ──────────────────────────────────────────────────────────────
   RobotGuardian — Background-embedded cinematic robot layer

   NOT a separate panel or section — this is a full-viewport
   background layer that places a cinematic robot image subtly
   emerging from one edge, fully blended into the dark scene.

   Features:
   • Mouse parallax (5-10px translate, NO rotation)
   • Idle micro breathing motion (subtle scale pulse)
   • Purple rim-light overlay via CSS
   • Multi-directional edge fade for seamless blending
   • Cinematic color treatment
   • Completely behind content (z-index: 2)
   • Responsive: hidden below 1300px
   ────────────────────────────────────────────────────────────── */

interface Props {
  side: 'left' | 'right';
}

function RobotGuardian({ side }: Props) {
  const imgRef = useRef<HTMLImageElement>(null);
  const raf = useRef(0);
  const target = useRef({ x: 0, y: 0 });
  const current = useRef({ x: 0, y: 0 });
  const breathPhase = useRef(0);

  const isLeft = side === 'left';

  /* ── Mouse parallax (5-10 px range, damped) ── */
  const onMove = useCallback((e: MouseEvent) => {
    const nx = (e.clientX / window.innerWidth) * 2 - 1;
    const ny = (e.clientY / window.innerHeight) * 2 - 1;
    target.current = { x: nx * 8, y: ny * 5 };
  }, []);

  useEffect(() => {
    window.addEventListener('mousemove', onMove);

    const tick = () => {
      // Damped interpolation for parallax
      current.current.x += (target.current.x - current.current.x) * 0.025;
      current.current.y += (target.current.y - current.current.y) * 0.025;

      // Idle breathing — barely noticeable scale pulse
      breathPhase.current += 0.008;
      const breath = Math.sin(breathPhase.current) * 0.003 + 1; // 1.000 → 1.003

      if (imgRef.current) {
        const flipX = isLeft ? '' : 'scaleX(-1) ';
        imgRef.current.style.transform =
          `${flipX}translate(${current.current.x}px, ${current.current.y}px) scale(${breath})`;
      }

      raf.current = requestAnimationFrame(tick);
    };
    raf.current = requestAnimationFrame(tick);

    return () => {
      window.removeEventListener('mousemove', onMove);
      cancelAnimationFrame(raf.current);
    };
  }, [onMove, isLeft]);

  return (
    <div
      className="robot-guardian"
      style={{
        position: 'absolute',
        inset: 0,
        zIndex: 2,
        pointerEvents: 'none',
        overflow: 'hidden',
      }}
    >
      {/* ── Robot image — positioned to one edge ── */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 0.65 }}
        transition={{ duration: 2.5, ease: 'easeOut', delay: 0.3 }}
        style={{
          position: 'absolute',
          [side]: '-2%',
          top: '50%',
          transform: 'translateY(-50%)',
          width: '38%',
          maxWidth: '520px',
          height: '100%',
        }}
      >
        <img
          ref={imgRef}
          src="/robot-sentinel.webp"
          alt=""
          aria-hidden="true"
          draggable={false}
          style={{
            width: '100%',
            height: '100%',
            objectFit: 'cover',
            objectPosition: isLeft ? 'right 25%' : 'left 25%',
            transform: isLeft ? 'none' : 'scaleX(-1)',
            filter: 'brightness(0.4) contrast(1.2) saturate(0.5) blur(1.2px)',
            willChange: 'transform',
            userSelect: 'none',
          }}
        />

        {/* ── Unified scene lighting: purple rim from inner edge ── */}
        <div
          style={{
            position: 'absolute',
            inset: 0,
            background: isLeft
              ? 'linear-gradient(110deg, rgba(124, 58, 237, 0.12) 0%, rgba(168, 85, 247, 0.08) 30%, transparent 55%)'
              : 'linear-gradient(250deg, rgba(124, 58, 237, 0.12) 0%, rgba(168, 85, 247, 0.08) 30%, transparent 55%)',
            mixBlendMode: 'screen',
          }}
        />

        {/* ── Purple color wash — shifts hue to match theme ── */}
        <div
          style={{
            position: 'absolute',
            inset: 0,
            background: 'linear-gradient(180deg, rgba(139, 92, 246, 0.15) 0%, rgba(88, 28, 135, 0.1) 100%)',
            mixBlendMode: 'color',
          }}
        />

        {/* ── EDGE DISSOLVE — makes robot melt into background ──
             Multiple gradients: inner edge, top, bottom, outer edge */}
        <div
          style={{
            position: 'absolute',
            inset: 0,
            background: isLeft
              ? `
                  linear-gradient(to right, transparent 0%, transparent 20%, rgba(10,10,26,0.15) 40%, rgba(10,10,26,0.6) 65%, rgba(10,10,26,1) 88%),
                  linear-gradient(to bottom, rgba(10,10,26,0.85) 0%, transparent 18%, transparent 75%, rgba(10,10,26,0.9) 100%),
                  linear-gradient(to left, transparent 85%, rgba(10,10,26,0.5) 100%)
                `
              : `
                  linear-gradient(to left, transparent 0%, transparent 20%, rgba(10,10,26,0.15) 40%, rgba(10,10,26,0.6) 65%, rgba(10,10,26,1) 88%),
                  linear-gradient(to bottom, rgba(10,10,26,0.85) 0%, transparent 18%, transparent 75%, rgba(10,10,26,0.9) 100%),
                  linear-gradient(to right, transparent 85%, rgba(10,10,26,0.5) 100%)
                `,
          }}
        />

        {/* ── Deep vignette — cinematic framing ── */}
        <div
          style={{
            position: 'absolute',
            inset: 0,
            boxShadow: 'inset 0 0 120px 60px rgba(10, 10, 26, 0.55)',
          }}
        />

        {/* ── Ambient purple glow on robot surface ── */}
        <div
          style={{
            position: 'absolute',
            top: '15%',
            [isLeft ? 'right' : 'left']: '5%',
            width: '60%',
            height: '50%',
            background: 'radial-gradient(ellipse, rgba(168, 85, 247, 0.06) 0%, transparent 65%)',
            filter: 'blur(40px)',
          }}
        />
      </motion.div>
    </div>
  );
}

export default memo(RobotGuardian);
