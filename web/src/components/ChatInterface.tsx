"use client";

import { useState, useRef, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Send, Loader2, Sparkles } from "lucide-react";
import { useAppContext, JournalFramework, ColorPalette } from "../app/context/AppContext";

type Message = {
  id: string;
  text: string;
  sender: "user" | "agent";
};

export default function ChatInterface() {
  const { setUiColorPalette, setUiAudioTexture, setJournalFramework, setActiveTab, useMock, setUseMock } = useAppContext();
  const [messages, setMessages] = useState<Message[]>([
    { id: "1", text: "Namaste. I am your Guru. How can I assist you with your day or help you find balance?", sender: "agent" }
  ]);
  const [inputValue, setInputValue] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async () => {
    if (!inputValue.trim()) return;

    const newUserMessage: Message = { id: Date.now().toString(), text: inputValue, sender: "user" };
    setMessages(prev => [...prev, newUserMessage]);
    setInputValue("");
    setIsLoading(true);

    try {
      // Use Next.js Proxy instead of exposing 8000 directly
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        // Sending session ID and mock preference for state preservation on backend
        body: JSON.stringify({ session_id: "user_session", message: newUserMessage.text, use_mock: useMock })
      });
      
      const data = await response.json();
      
      // Update Context State dynamically
      if (data.ui_color_palette) setUiColorPalette(data.ui_color_palette as ColorPalette);
      if (data.journal_framework_type) {
        setJournalFramework(data.journal_framework_type as JournalFramework);
        if (data.journal_framework_type === "split") {
            setActiveTab("practice");
        }
      }
      if (data.ui_audio_texture) setUiAudioTexture(data.ui_audio_texture);
      
      const newAgentMessage: Message = { 
        id: (Date.now() + 1).toString(), 
        text: data.chat_response || JSON.stringify(data), 
        sender: "agent" 
      };
      
      setMessages(prev => [...prev, newAgentMessage]);
    } catch (error) {
      console.error("Error communicating with backend:", error);
      const errorMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: "I am having trouble connecting to the backend right now.",
        sender: "agent"
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter") {
      handleSendMessage();
    }
  };

  return (
    <div className="flex flex-col h-[600px] max-w-2xl w-full mx-auto bg-slate-900/40 backdrop-blur-md rounded-3xl border border-slate-700/50 shadow-2xl overflow-hidden mt-8">
      {/* Header */}
      <div className="p-4 border-b border-slate-700/50 flex items-center justify-between bg-slate-800/50">
        <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-full bg-gradient-to-tr from-amber-400 to-orange-500 flex items-center justify-center shadow-lg">
              <Sparkles className="w-5 h-5 text-white" />
            </div>
            <div>
              <h2 className="text-white font-semibold flex items-center gap-2">GitaMind Guide</h2>
              <p className="text-xs text-slate-400 flex items-center gap-1">
                <span className={`w-2 h-2 rounded-full inline-block animate-pulse ${useMock ? 'bg-amber-500' : 'bg-green-500'}`}></span>
                {useMock ? 'Mock ADK Active' : 'Real ADK Active'}
              </p>
            </div>
        </div>
        
        <button 
          onClick={() => setUseMock(!useMock)}
          className={`px-3 py-1.5 text-xs font-medium rounded-full transition-colors border ${useMock ? 'bg-amber-500/20 text-amber-300 border-amber-500/30' : 'bg-slate-700 text-slate-300 border-slate-600 hover:bg-slate-600'}`}
        >
          {useMock ? 'Mocked Mode' : 'Toggle Mock'}
        </button>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        <AnimatePresence>
          {messages.map((message) => (
            <motion.div
              key={message.id}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.9 }}
              transition={{ duration: 0.3 }}
              className={`flex ${message.sender === "user" ? "justify-end" : "justify-start"}`}
            >
              <div
                className={`max-w-[80%] rounded-2xl px-4 py-3 shadow-md ${
                  message.sender === "user"
                    ? "bg-gradient-to-r from-blue-600 to-blue-500 text-white rounded-tr-none"
                    : "bg-slate-800/80 text-slate-100 rounded-tl-none border border-slate-700/50"
                }`}
              >
                <p className="text-sm leading-relaxed">{message.text}</p>
              </div>
            </motion.div>
          ))}
          {isLoading && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              className="flex justify-start"
            >
              <div className="bg-slate-800/80 rounded-2xl px-5 py-3 shadow-md rounded-tl-none border border-slate-700/50">
                <Loader2 className="w-5 h-5 text-amber-500 animate-spin" />
              </div>
            </motion.div>
          )}
        </AnimatePresence>
        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <div className="p-4 bg-slate-800/50 border-t border-slate-700/50">
        <div className="relative flex items-center">
          <input
            type="text"
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Seek wisdom or manage tasks..."
            className="w-full bg-slate-900/50 text-white rounded-full pl-5 pr-12 py-3 border border-slate-600 focus:outline-none focus:border-amber-500 focus:ring-1 focus:ring-amber-500 transition-all"
            disabled={isLoading}
          />
          <button
            onClick={handleSendMessage}
            disabled={isLoading || !inputValue.trim()}
            className="absolute right-2 p-2 rounded-full bg-amber-500 text-slate-900 hover:bg-amber-400 disabled:opacity-50 disabled:hover:bg-amber-500 transition-colors"
          >
            <Send className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
}
