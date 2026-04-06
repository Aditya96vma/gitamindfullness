"use client";

import { useAppContext } from "@/app/context/AppContext";
import { MessageSquare, BookOpen, CalendarDays } from "lucide-react";

export default function BottomNav() {
  const { activeTab, setActiveTab } = useAppContext();

  const tabs = [
    { id: "converse", label: "Converse", icon: MessageSquare },
    { id: "practice", label: "Practice", icon: BookOpen },
    { id: "today", label: "Today", icon: CalendarDays },
  ] as const;

  return (
    <div className="fixed bottom-0 left-0 right-0 p-6 flex justify-center z-50 pointer-events-none">
      <div className="bg-slate-800/80 backdrop-blur-md border border-slate-700 p-2 rounded-full flex gap-2 pointer-events-auto shadow-2xl">
        {tabs.map((tab) => {
          const Icon = tab.icon;
          const isActive = activeTab === tab.id;
          return (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`flex items-center gap-2 px-5 py-2.5 rounded-full text-sm font-medium transition-all ${
                isActive ? "bg-amber-500/20 text-amber-400" : "text-slate-400 hover:text-slate-200 hover:bg-slate-700/50"
              }`}
            >
              <Icon className="w-4 h-4" />
              {isActive && <span>{tab.label}</span>}
            </button>
          );
        })}
      </div>
    </div>
  );
}
