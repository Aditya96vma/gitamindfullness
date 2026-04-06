"use client";

import { motion } from "framer-motion";
import { useAppContext } from "./context/AppContext";
import ChatInterface from "@/components/ChatInterface";
import PracticeTab from "@/components/PracticeTab";
import TodayTab from "@/components/TodayTab";
import BottomNav from "@/components/BottomNav";

export default function Home() {
  const { uiColorPalette, activeTab } = useAppContext();

  // Dynamic Background based on uiColorPalette Context
  const paletteClasses = {
    deep_slate: "bg-[#0f1117] from-blue-900/20 to-[#0f1117]",
    warm_gold: "bg-[#1f1a14] from-amber-900/20 to-[#1f1a14]",
  };
  
  const currentPalette = paletteClasses[uiColorPalette] || paletteClasses.deep_slate;

  return (
    <main className={`min-h-screen relative overflow-hidden flex flex-col items-center py-20 px-4 transition-colors duration-1000 ease-in-out bg-gradient-to-b ${currentPalette}`}>
      
      {/* Background Decorators & Glowing Orb */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-full h-full pointer-events-none z-0 flex items-center justify-center">
        <motion.div
           animate={{ 
             scale: [1, 1.05, 1],
             opacity: [0.15, 0.25, 0.15] 
           }}
           transition={{ 
             duration: 6, 
             repeat: Infinity,
             ease: "easeInOut" 
           }}
           className={`w-[600px] h-[600px] rounded-full blur-[120px] mix-blend-screen transition-colors duration-1000 ${uiColorPalette === 'warm_gold' ? 'bg-amber-500/30' : 'bg-blue-400/20'}`}
        />
      </div>

      {/* Header text rendering logic based on active tab */}
      <div className="z-10 text-center max-w-3xl mb-4 transition-all pb-10">
        <h1 className="text-4xl md:text-6xl font-bold tracking-tight text-transparent bg-clip-text bg-gradient-to-br from-slate-100 to-slate-400 drop-shadow-sm">
          {activeTab === 'converse' && 'Find Your Center'}
          {activeTab === 'practice' && 'Observe Your Self'}
          {activeTab === 'today' && 'Align Your Actions'}
        </h1>
      </div>

      {/* Main App Interface Area */}
      <div className="z-10 w-full max-w-4xl mx-auto flex flex-col pt-10">
        {activeTab === "converse" && <ChatInterface />}
        {activeTab === "practice" && <PracticeTab />}
        {activeTab === "today" && <TodayTab />}
      </div>

      {/* Persistence Controls */}
      <BottomNav />
    </main>
  );
}
