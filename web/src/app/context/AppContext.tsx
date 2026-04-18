"use client";

import React, { createContext, useContext, useState, ReactNode } from "react";

export type JournalFramework = "saksi" | "split" | "impermanence";
export type ColorPalette = "warm_gold" | "deep_slate";

interface AppContextProps {
  uiColorPalette: ColorPalette;
  setUiColorPalette: (palette: ColorPalette) => void;
  uiAudioTexture: string;
  setUiAudioTexture: (audio: string) => void;
  journalFramework: JournalFramework;
  setJournalFramework: (framework: JournalFramework) => void;
  simulatedDay: string;
  setSimulatedDay: (day: string) => void;
  activeTab: "converse" | "practice" | "today";
  setActiveTab: (tab: "converse" | "practice" | "today") => void;
  useMock: boolean;
  setUseMock: (mock: boolean) => void;
}

const AppContext = createContext<AppContextProps | undefined>(undefined);

export const AppProvider = ({ children }: { children: ReactNode }) => {
  const [uiColorPalette, setUiColorPalette] = useState<ColorPalette>("deep_slate");
  const [uiAudioTexture, setUiAudioTexture] = useState("ambient_om_chant.mp3");
  const [journalFramework, setJournalFramework] = useState<JournalFramework>("saksi");
  const [simulatedDay, setSimulatedDay] = useState("Day 1");
  const [activeTab, setActiveTab] = useState<"converse" | "practice" | "today">("converse");
  const [useMock, setUseMock] = useState<boolean>(true);

  return (
    <AppContext.Provider
      value={{
        uiColorPalette, setUiColorPalette,
        uiAudioTexture, setUiAudioTexture,
        journalFramework, setJournalFramework,
        simulatedDay, setSimulatedDay,
        activeTab, setActiveTab,
        useMock, setUseMock
      }}
    >
      {children}
    </AppContext.Provider>
  );
};

export const useAppContext = () => {
  const context = useContext(AppContext);
  if (!context) throw new Error("useAppContext must be used within AppProvider");
  return context;
};
