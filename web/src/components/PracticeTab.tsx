"use client";

import { useAppContext } from "@/app/context/AppContext";

export default function PracticeTab() {
  const { journalFramework } = useAppContext();

  return (
    <div className="flex flex-col h-[600px] max-w-2xl w-full mx-auto bg-slate-900/40 backdrop-blur-md rounded-3xl border border-slate-700/50 shadow-2xl p-6 mt-8 overflow-y-auto">
      <h2 className="text-2xl text-white font-semibold mb-4">Practice Journal</h2>
      <p className="text-slate-400 mb-6 text-sm">
        Current framework: <span className="text-amber-500 font-mono bg-amber-500/10 px-2 py-1 rounded">{journalFramework}</span>
      </p>

      {journalFramework === "saksi" && (
        <div className="space-y-4">
          <p className="text-slate-300 italic">Observe your thoughts without attachment.</p>
          <textarea className="w-full h-48 bg-slate-800/50 border border-slate-700 rounded-xl p-4 text-white focus:ring-1 focus:ring-amber-500 transition-all outline-none" placeholder="What are you observing right now?" />
        </div>
      )}

      {journalFramework === "split" && (
        <div className="grid grid-cols-2 gap-4 h-full">
          <div className="flex flex-col space-y-2">
            <label className="text-slate-300 text-sm">The Disturbance (Prakriti)</label>
            <textarea className="w-full flex-1 bg-slate-800/50 border border-slate-700 rounded-xl p-4 text-white outline-none" placeholder="What is currently troubling you?" />
          </div>
          <div className="flex flex-col space-y-2">
            <label className="text-slate-300 text-sm">The Witness (Purusha)</label>
            <textarea className="w-full flex-1 bg-slate-800/50 border border-slate-700 rounded-xl p-4 text-white outline-none" placeholder="How does the unchanged self observe this?" />
          </div>
        </div>
      )}

      {journalFramework === "impermanence" && (
        <div className="space-y-4">
          <p className="text-slate-300 italic">&quot;This too shall pass.&quot; Write down your current state and visually release it.</p>
          <textarea className="w-full h-32 bg-slate-800/50 border border-slate-700 rounded-xl p-4 text-white outline-none" placeholder="Fears, desires, outcomes..." />
          <button className="w-full py-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-600 transition-colors">Release (Let Go)</button>
        </div>
      )}
    </div>
  );
}
