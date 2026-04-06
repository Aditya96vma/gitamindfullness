"use client";

import { useAppContext } from "@/app/context/AppContext";
import { CheckCircle2, Circle, Clock } from "lucide-react";

export default function TodayTab() {
  const { simulatedDay } = useAppContext();

  // Mock tasks simulated by MCP. In future, fetch these from backend state API.
  const tasks = [
    { id: 1, title: "Review product roadmap", status: "completed", type: "duty" },
    { id: 2, title: "Weekly sync meeting", status: "pending", type: "suspended" }, // Suspended by Gurus advice
    { id: 3, title: "Evening meditation", status: "pending", type: "practice" },
  ];

  return (
    <div className="flex flex-col h-[600px] max-w-2xl w-full mx-auto bg-slate-900/40 backdrop-blur-md rounded-3xl border border-slate-700/50 shadow-2xl p-6 mt-8">
      <div className="flex items-center justify-between mb-8 pb-4 border-b border-slate-700/50">
        <h2 className="text-2xl text-white font-semibold">Today&apos;s Alignment</h2>
        <span className="text-amber-500 font-mono text-sm bg-amber-500/10 px-3 py-1 rounded-full">{simulatedDay}</span>
      </div>

      <div className="space-y-4 flex-1 overflow-y-auto pr-2">
        {tasks.map(task => (
          <div key={task.id} className={`flex items-center justify-between p-4 rounded-xl border ${
            task.type === 'suspended' ? 'bg-slate-800/30 border-blue-900/50 text-slate-500' :
            task.status === 'completed' ? 'bg-slate-800/30 border-green-900/50 text-slate-400 line-through' :
            'bg-slate-800/80 border-slate-700 text-slate-200'
          }`}>
            <div className="flex items-center gap-3">
              {task.status === 'completed' ? <CheckCircle2 className="w-5 h-5 text-green-500" /> : <Circle className="w-5 h-5" />}
              <span>{task.title}</span>
            </div>
            {task.type === 'suspended' && (
              <span className="text-xs flex items-center gap-1 text-amber-500 bg-amber-500/10 px-2 py-1 rounded">
                <Clock className="w-3 h-3" /> Suspended
              </span>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
