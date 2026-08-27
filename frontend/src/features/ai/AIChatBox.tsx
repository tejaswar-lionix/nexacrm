import React, { useState } from "react";
import { Bot, Send, Sparkles, User, ShieldCheck } from "lucide-react";
import { Button } from "@/components/ui/Button";

export const AIChatBox: React.FC = () => {
  const [messages, setMessages] = useState([
    { role: "assistant", content: "Hello! I am your NexaCRM AI Co-Pilot. I can answer business analytics questions, inspect high-value deals at risk, or draft follow-up emails." }
  ]);
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (!input.trim()) return;
    const userMsg = { role: "user", content: input };
    setMessages((prev) => [...prev, userMsg]);
    setInput("");

    // Simulated AI response
    setTimeout(() => {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: `Analysis for "${input}":\n\n• Retrieved 2 active enterprise opportunities strictly in ElevateIQ Softtech organization.\n• Identified high close probability for Bharat FinTech Solutions (80%). Recommended follow-up: Send security compliance packet.`
        }
      ]);
    }, 600);
  };

  return (
    <div className="rounded-xl border border-slate-800 bg-slate-900/50 flex flex-col h-[520px]">
      <div className="p-4 border-b border-slate-800 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <Bot className="h-5 w-5 text-indigo-400" />
          <span className="font-semibold text-white text-sm">CRM AI Intelligence Agent</span>
        </div>
        <span className="text-xs text-emerald-400 flex items-center gap-1">
          <ShieldCheck className="h-3.5 w-3.5" /> Prompt Firewall Active
        </span>
      </div>

      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((m, i) => (
          <div key={i} className={`flex gap-3 ${m.role === "user" ? "justify-end" : "justify-start"}`}>
            {m.role === "assistant" && (
              <div className="h-7 w-7 rounded-lg bg-indigo-600 flex items-center justify-center text-white shrink-0 mt-0.5">
                <Sparkles className="h-3.5 w-3.5" />
              </div>
            )}
            <div className={`p-3.5 rounded-xl max-w-md text-sm whitespace-pre-line leading-relaxed ${
              m.role === "user" ? "bg-indigo-600 text-white" : "bg-slate-950 border border-slate-800 text-slate-200"
            }`}>
              {m.content}
            </div>
          </div>
        ))}
      </div>

      <div className="p-3 border-t border-slate-800 flex gap-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
          placeholder="Ask AI: e.g. Which deals are at risk this week?..."
          className="flex-1 rounded-lg bg-slate-950 border border-slate-800 px-3.5 py-2 text-sm text-slate-200 placeholder-slate-500 focus:outline-none focus:border-indigo-500"
        />
        <Button onClick={handleSend} size="sm">
          <Send className="h-4 w-4" />
        </Button>
      </div>
    </div>
  );
};
