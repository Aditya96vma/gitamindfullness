"use client";

import { useState } from "react";
import { useAppContext } from "@/app/context/AppContext";
import { Loader2, CheckCircle2, ArrowRight } from "lucide-react";

export default function PracticeTab() {
  const { journalFramework } = useAppContext();
  const [actionInput, setActionInput] = useState("");
  const [outcomeInput, setOutcomeInput] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isSuccess, setIsSuccess] = useState(false);

  const handleSubmitSplit = async () => {
    if (!actionInput.trim() || !outcomeInput.trim()) return;
    
    setIsSubmitting(true);
    try {
      const response = await fetch("/api/journal", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          framework: "split",
          inputs: {
            action: actionInput,
            outcome: outcomeInput
          }
        })
      });
      
      if (response.ok) {
        setIsSuccess(true);
        setActionInput("");
        setOutcomeInput("");
        setTimeout(() => setIsSuccess(false), 3000);
      }
    } catch (error) {
      console.error("Journal submission failed:", error);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="flex flex-col h-[600px] max-w-2xl w-full mx-auto bg-slate-900/40 backdrop-blur-md rounded-3xl border border-slate-700/50 shadow-2xl p-6 mt-8 overflow-y-auto">
      <div className="flex items-center justify-between mb-6">
        <div>
          <h2 className="text-2xl text-white font-semibold">Practice Journal</h2>
          <p className="text-slate-400 text-xs mt-1">Structured reflection & cognitive alignment</p>
        </div>
        <div className="text-right">
          <span className="text-[10px] uppercase tracking-wider text-slate-500 block mb-1">Active Framework</span>
          <span className="text-amber-500 font-mono text-xs bg-amber-500/10 px-2 py-1 rounded border border-amber-500/20">{journalFramework}</span>
        </div>
      </div>

      {journalFramework === "saksi" && (
        <div className="space-y-4">
          <div className="p-4 bg-slate-800/30 rounded-2xl border border-slate-700/50">
            <p className="text-slate-300 italic text-sm font-serif">"Observe your thoughts like clouds passing through the sky of consciousness. You are the sky, not the clouds."</p>
          </div>
          <textarea 
            className="w-full h-64 bg-slate-800/50 border border-slate-700 rounded-2xl p-4 text-white focus:ring-1 focus:ring-amber-500 transition-all outline-none resize-none" 
            placeholder="Witness your internal state..." 
          />
          <button className="w-full py-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-600 transition-colors text-sm font-medium">Record Observation</button>
        </div>
      )}

      {journalFramework === "split" && (
        <div className="flex flex-col h-full space-y-6">
          <div className="p-4 bg-amber-500/5 rounded-2xl border border-amber-500/10">
            <p className="text-amber-200/80 text-sm font-serif italic text-center">
              "Karmanye vadhikaraste ma phaleshu kadachana"<br/>
              <span className="text-[10px] not-italic text-slate-500 uppercase tracking-widest mt-1 block">— Duty is yours, results are not —</span>
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 flex-1">
            <div className="flex flex-col space-y-3">
              <div className="flex items-center gap-2">
                <div className="w-5 h-5 rounded-full bg-blue-500/20 flex items-center justify-center border border-blue-500/30">
                  <span className="text-[10px] text-blue-400 font-bold">A</span>
                </div>
                <label className="text-slate-100 text-sm font-medium">The Action (Effort)</label>
              </div>
              <p className="text-[11px] text-slate-400 px-1">What is within your control right now? Focus solely on your contribution.</p>
              <textarea 
                value={actionInput}
                onChange={(e) => setActionInput(e.target.value)}
                className="w-full flex-1 bg-slate-900/60 border border-slate-700/50 rounded-2xl p-4 text-white outline-none focus:border-blue-500/50 transition-all resize-none shadow-inner" 
                placeholder="Ex: I will complete the design draft by 5pm..." 
              />
            </div>

            <div className="flex flex-col space-y-3">
              <div className="flex items-center gap-2">
                <div className="w-5 h-5 rounded-full bg-orange-500/20 flex items-center justify-center border border-orange-500/30">
                  <span className="text-[10px] text-orange-400 font-bold">B</span>
                </div>
                <label className="text-slate-100 text-sm font-medium">The Outcome (Fruit)</label>
              </div>
              <p className="text-[11px] text-slate-400 px-1">What is the external result you are anxious about? Identify what must be surrendered.</p>
              <textarea 
                value={outcomeInput}
                onChange={(e) => setOutcomeInput(e.target.value)}
                className="w-full flex-1 bg-slate-900/60 border border-slate-700/50 rounded-2xl p-4 text-white outline-none focus:border-orange-500/50 transition-all resize-none shadow-inner" 
                placeholder="Ex: Whether the team approves or likes it..." 
              />
            </div>
          </div>

          <button 
            onClick={handleSubmitSplit}
            disabled={isSubmitting || !actionInput.trim() || !outcomeInput.trim()}
            className={`w-full py-4 rounded-2xl font-bold text-sm tracking-widest uppercase transition-all flex items-center justify-center gap-2 shadow-lg ${
              isSuccess 
                ? "bg-green-600 text-white" 
                : "bg-gradient-to-r from-amber-500 to-orange-600 text-slate-900 hover:opacity-90 active:scale-[0.98]"
            } disabled:opacity-30 disabled:grayscale`}
          >
            {isSubmitting ? (
              <Loader2 className="w-5 h-5 animate-spin" />
            ) : isSuccess ? (
              <CheckCircle2 className="w-5 h-5" />
            ) : (
              <>Surrender Outcome <ArrowRight className="w-4 h-4" /></>
            )}
          </button>
        </div>
      )}

      {journalFramework === "impermanence" && (
        <div className="space-y-4">
          <p className="text-slate-300 italic font-serif">"This too shall pass. Emotions are visitors, let them come and go."</p>
          <textarea className="w-full h-48 bg-slate-800/50 border border-slate-700 rounded-2xl p-4 text-white outline-none focus:ring-1 focus:ring-amber-500 transition-all resize-none" placeholder="What feels heavy right now?" />
          <button className="w-full py-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-600 transition-colors text-sm font-medium">Release into the Infinite</button>
        </div>
      )}
    </div>
  );
}
