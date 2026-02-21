import { motion } from 'framer-motion';
import { Shield, ArrowRight, Sparkles, CheckCircle, Zap, Activity, BarChart3, Award, Lock, Globe } from 'lucide-react';
import AnimatedBackground from './AnimatedBackground';

interface LandingPageProps {
  onStartAudit: () => void;
}

export default function LandingPage({ onStartAudit }: LandingPageProps) {
  const features = [
    { icon: CheckCircle, text: 'Bias Detection', color: 'text-rose-400' },
    { icon: Activity, text: 'Drift Monitoring', color: 'text-purple' },
    { icon: Zap, text: 'Explainability', color: 'text-sky-400' },
    { icon: BarChart3, text: 'Risk Scoring', color: 'text-teal' },
  ];

  const stats = [
    { value: '99.9%', label: 'Accuracy' },
    { value: '<2s', label: 'Analysis Time' },
    { value: '50+', label: 'Bias Metrics' },
    { value: '24/7', label: 'Monitoring' },
  ];

  return (
    <div className="min-h-screen flex items-center justify-center relative overflow-hidden">
      {/* Premium animated background */}
      <AnimatedBackground />
      
      {/* Animated grid background */}
      <div className="grid-bg" />
      
      {/* ─── Layer 2: Center Focus Mask ───
           Dark radial gradient strongest at center, fades to edges.
           Visually anchors the center column and pushes
           robots into the background depth. */}
      <div className="absolute inset-0 pointer-events-none" style={{ zIndex: 3 }}>
        {/* Primary center anchor — strong dark oval behind text */}
        <motion.div
          className="absolute inset-0"
          animate={{
            opacity: [0.92, 1, 0.92],
          }}
          transition={{
            duration: 8,
            repeat: Infinity,
            ease: 'easeInOut',
          }}
          style={{
            background: `
              radial-gradient(ellipse 48% 62% at 50% 48%, rgba(10,10,26,0.88) 0%, rgba(10,10,26,0.55) 45%, transparent 100%)
            `,
          }}
        />
        {/* Top veil */}
        <div className="absolute inset-0 bg-gradient-to-b from-navy/60 via-transparent to-transparent" />
        {/* Bottom veil */}
        <div className="absolute inset-0 bg-gradient-to-b from-transparent via-transparent to-navy/80" />
        {/* Soft purple glow — anchors visual center */}
        <motion.div
          className="absolute"
          animate={{
            opacity: [0.5, 0.8, 0.5],
          }}
          transition={{
            duration: 6,
            repeat: Infinity,
            ease: 'easeInOut',
          }}
          style={{
            top: '28%',
            left: '50%',
            transform: 'translateX(-50%)',
            width: '35%',
            height: '30%',
            background: 'radial-gradient(ellipse, rgba(168, 85, 247, 0.06) 0%, transparent 70%)',
            filter: 'blur(50px)',
          }}
        />
      </div>
      
      {/* Floating purple particles — ambient drift */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none" style={{ zIndex: 4 }}>
        {[...Array(20)].map((_, i) => (
          <motion.div
            key={i}
            className="absolute rounded-full"
            style={{
              left: `${Math.random() * 100}%`,
              top: `${Math.random() * 100}%`,
              width: Math.random() * 2.5 + 0.5,
              height: Math.random() * 2.5 + 0.5,
              background: i % 3 === 0 ? '#A855F7' : i % 3 === 1 ? '#C084FC' : '#D946EF',
            }}
            animate={{
              y: [0, -30, 0],
              opacity: [0.05, 0.35, 0.05],
              scale: [1, 1.4, 1],
            }}
            transition={{
              duration: 8 + Math.random() * 6,
              repeat: Infinity,
              delay: Math.random() * 5,
              ease: 'easeInOut',
            }}
          />
        ))}
      </div>

      {/* ─── Layer 3: Content ───
           Mathematically centered via flex on the outer wrapper.
           Highest z-index. Text centered via text-align. */}
      <div
        style={{
          position: 'relative',
          zIndex: 10,
          width: '100%',
          maxWidth: '1060px',
          margin: '0 auto',
          padding: '0 2rem',
          display: 'flex',
          flexDirection: 'column' as const,
          alignItems: 'center',
          textAlign: 'center',
        }}
      >
        {/* Premium badge with 3D effect */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-purple/10 border border-purple/30 mb-8 animate-float"
          whileHover={{ 
            scale: 1.05,
            rotateX: 5,
            z: 20,
            boxShadow: '0 10px 30px rgba(168, 85, 247, 0.3)',
          }}
          style={{ 
            perspective: 1000,
            transformStyle: 'preserve-3d',
            cursor: 'pointer',
          }}
        >
          <Award size={14} style={{ color: '#A855F7' }} />
          <span className="text-xs font-medium text-purple">Enterprise AI Governance Platform</span>
        </motion.div>

        {/* Logo/Icon with 3D Animation */}
        <motion.div
          initial={{ opacity: 0, scale: 0.8 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.8, ease: [0.16, 1, 0.3, 1] }}
          className="mb-10"
          style={{ perspective: 1500 }}
        >
          <motion.div
            className="relative inline-block"
            animate={{ 
              y: [0, -8, 0],
              rotateY: [-5, 5, -5],
            }}
            transition={{ 
              y: { duration: 5, repeat: Infinity, ease: "easeInOut" },
              rotateY: { duration: 8, repeat: Infinity, ease: "easeInOut" },
            }}
            style={{ transformStyle: 'preserve-3d' }}
            whileHover={{
              scale: 1.1,
              rotateY: 20,
              z: 50,
            }}
          >
            <div className="relative w-36 h-36 mx-auto">
              {/* Outer glow rings */}
              <motion.div
                className="absolute inset-0 rounded-full"
                style={{ border: '1px solid rgba(168, 85, 247, 0.3)' }}
                animate={{ scale: [1, 1.2, 1], opacity: [0.5, 0.2, 0.5] }}
                transition={{ duration: 3, repeat: Infinity }}
              />
              <motion.div
                className="absolute inset-4 rounded-full"
                style={{ border: '1px solid rgba(168, 85, 247, 0.4)' }}
                animate={{ scale: [1, 1.15, 1], opacity: [0.6, 0.3, 0.6] }}
                transition={{ duration: 3, repeat: Infinity, delay: 0.5 }}
              />
              <motion.div
                className="absolute inset-8 rounded-full"
                style={{ border: '1px solid rgba(217, 70, 239, 0.5)' }}
                animate={{ scale: [1, 1.1, 1], opacity: [0.7, 0.4, 0.7] }}
                transition={{ duration: 3, repeat: Infinity, delay: 1 }}
              />
              
              {/* Purple glow effect */}
              <div className="absolute inset-0 bg-purple/15 rounded-full blur-2xl animate-pulse-slow" />
              <div className="absolute inset-4 bg-purple/10 rounded-full blur-xl" />
              
              {/* Shield icon */}
              <div className="absolute inset-0 flex items-center justify-center">
                <div className="relative">
                  <Shield 
                    size={64} 
                    className="text-purple drop-shadow-[0_0_30px_rgba(168,85,247,0.6)]" 
                    strokeWidth={1.5}
                  />
                  {/* Inner sparkle */}
                  <motion.div
                    className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2"
                    animate={{ rotate: 360, scale: [1, 1.2, 1] }}
                    transition={{ duration: 10, repeat: Infinity, ease: "linear" }}
                  >
                    <Sparkles size={20} style={{ color: '#C084FC' }} />
                  </motion.div>
                </div>
              </div>
              
              {/* Orbiting particles */}
              {[0, 120, 240].map((_angle, i) => (
                <motion.div
                  key={i}
                  className="absolute w-2 h-2 rounded-full"
                  style={{ 
                    top: '50%', 
                    left: '50%',
                    background: i === 0 ? '#A855F7' : i === 1 ? '#C084FC' : '#D946EF',
                    boxShadow: `0 0 10px ${i === 0 ? '#A855F7' : i === 1 ? '#C084FC' : '#D946EF'}`,
                  }}
                  animate={{
                    rotate: 360,
                  }}
                  transition={{
                    duration: 8,
                    repeat: Infinity,
                    ease: "linear",
                    delay: i * 0.3,
                  }}
                >
                  <motion.div
                    style={{ 
                      position: 'absolute',
                      top: -55,
                      left: -3,
                    }}
                  />
                </motion.div>
              ))}
            </div>
          </motion.div>
        </motion.div>

        {/* Title */}
        <motion.h1
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.3, ease: [0.16, 1, 0.3, 1] }}
          className="font-space font-bold mb-6 tracking-tight text-center"
          style={{ 
            fontSize: 'clamp(2.5rem, 8vw, 6rem)', 
            lineHeight: 1.1,
          }}
        >
          <span className="bg-gradient-to-r from-white via-platinum to-white/80 bg-clip-text text-transparent">Sentinel</span><span className="bg-gradient-to-r from-purple via-purple-light to-purple-electric bg-clip-text text-transparent">AI</span>
        </motion.h1>

        {/* Premium tagline */}
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.5, ease: [0.16, 1, 0.3, 1] }}
          className="text-2xl md:text-3xl font-space font-medium mb-4 text-center w-full"
        >
          <span className="text-purple-gradient">Verify to Trust AI</span>
        </motion.p>

        {/* Subtitle */}
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.6, ease: [0.16, 1, 0.3, 1] }}
          className="text-lg text-white/40 mb-10 max-w-2xl leading-relaxed text-center"
        >
          Enterprise-grade continuous AI auditing. Detect bias, monitor drift, 
          ensure explainability — all in real-time.
        </motion.p>

        {/* Stats row with 3D effect */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.7 }}
          className="flex items-center justify-center gap-8 mb-10"
          style={{ perspective: 1000 }}
        >
          {stats.map((stat, index) => (
            <motion.div
              key={stat.label}
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: 0.8 + index * 0.1 }}
              className="text-center"
              whileHover={{ 
                scale: 1.1, 
                rotateY: 10,
                z: 30,
              }}
              style={{ 
                transformStyle: 'preserve-3d',
                cursor: 'pointer',
              }}
            >
              <motion.div 
                className="text-2xl font-space font-bold text-purple"
                animate={{
                  textShadow: [
                    '0 0 10px rgba(168, 85, 247, 0.5)',
                    '0 0 20px rgba(168, 85, 247, 0.8)',
                    '0 0 10px rgba(168, 85, 247, 0.5)',
                  ],
                }}
                transition={{ duration: 2, repeat: Infinity }}
              >
                {stat.value}
              </motion.div>
              <div className="text-xs text-white/30 mt-1">{stat.label}</div>
            </motion.div>
          ))}
        </motion.div>

        {/* Premium CTA Button with 3D Animation */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.9, ease: [0.16, 1, 0.3, 1] }}
          style={{ perspective: 1000 }}
        >
          <motion.button
            onClick={onStartAudit}
            className="glow-button group relative overflow-hidden"
            whileHover={{ 
              scale: 1.05,
              rotateX: 5,
              rotateY: 5,
              z: 50,
            }}
            whileTap={{ scale: 0.98 }}
            animate={{
              y: [0, -10, 0],
              rotateX: [0, 2, 0],
            }}
            transition={{
              y: { duration: 3, repeat: Infinity, ease: "easeInOut" },
              rotateX: { duration: 3, repeat: Infinity, ease: "easeInOut" },
            }}
            style={{
              transformStyle: 'preserve-3d',
              boxShadow: '0 20px 60px rgba(168, 85, 247, 0.4), 0 0 100px rgba(168, 85, 247, 0.3), inset 0 0 30px rgba(255, 255, 255, 0.1)',
            }}
            onMouseMove={(e) => {
              const rect = e.currentTarget.getBoundingClientRect();
              const x = (e.clientX - rect.left) / rect.width - 0.5;
              const y = (e.clientY - rect.top) / rect.height - 0.5;
              e.currentTarget.style.transform = `perspective(1000px) rotateY(${x * 10}deg) rotateX(${-y * 10}deg) translateZ(20px)`;
            }}
            onMouseLeave={(e) => {
              e.currentTarget.style.transform = 'perspective(1000px) rotateY(0deg) rotateX(0deg) translateZ(0px)';
            }}
          >
            <motion.div
              className="absolute inset-0 bg-gradient-to-r from-purple-electric/30 via-purple-light/30 to-purple/30"
              animate={{
                x: ['-100%', '100%'],
              }}
              transition={{
                duration: 2,
                repeat: Infinity,
                ease: "linear",
              }}
              style={{ transformStyle: 'preserve-3d', transform: 'translateZ(10px)' }}
            />
            <span className="flex items-center gap-3 font-space font-semibold text-lg relative" style={{ transformStyle: 'preserve-3d', transform: 'translateZ(20px)' }}>
              <motion.span
                animate={{ 
                  textShadow: [
                    '0 0 20px rgba(255,255,255,0.5)',
                    '0 0 40px rgba(255,255,255,0.8)',
                    '0 0 20px rgba(255,255,255,0.5)',
                  ]
                }}
                transition={{ duration: 2, repeat: Infinity }}
              >
                Start AI Audit
              </motion.span>
              <motion.div
                animate={{ x: [0, 5, 0] }}
                transition={{ duration: 1.5, repeat: Infinity }}
              >
                <ArrowRight size={22} />
              </motion.div>
            </span>
          </motion.button>
        </motion.div>

        {/* Feature pills with 3D effects */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 1, delay: 1.2 }}
          className="mt-14 flex items-center justify-center gap-4 flex-wrap"
          style={{ perspective: 1200 }}
        >
          {features.map((feature, index) => (
            <motion.div
              key={feature.text}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 1.3 + index * 0.1 }}
              className="flex items-center gap-2 px-5 py-2.5 rounded-full bg-charcoal/50 border border-purple/10 backdrop-blur-sm hover:border-purple/30 transition-all duration-300"
              whileHover={{ 
                scale: 1.1,
                rotateY: 5,
                z: 20,
                boxShadow: '0 10px 40px rgba(168, 85, 247, 0.3)',
              }}
              style={{ 
                transformStyle: 'preserve-3d',
                cursor: 'pointer',
              }}
            >
              <motion.div
                animate={{ rotate: [0, 360] }}
                transition={{ duration: 3, repeat: Infinity, ease: "linear" }}
              >
                <feature.icon size={16} className={feature.color} />
              </motion.div>
              <span className="text-sm text-white/50">{feature.text}</span>
            </motion.div>
          ))}
        </motion.div>

        {/* Trust badges - Premium styling */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 1, delay: 1.6 }}
          className="mt-14 flex items-center justify-center gap-6"
        >
          {[
            { icon: Lock, text: 'SOC 2 Type II' },
            { icon: Globe, text: 'GDPR Compliant' },
            { icon: Award, text: 'ISO 27001' },
          ].map((badge, _i) => (
            <div key={badge.text} className="flex items-center gap-2 text-white/20">
              <badge.icon size={12} />
              <span className="text-xs">{badge.text}</span>
            </div>
          ))}
        </motion.div>
      </div>
    </div>
  );
}
