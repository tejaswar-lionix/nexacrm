"use client";
import React, { useState } from "react";
import { 
  Users, Building2, TrendingUp, DollarSign, Bot, ShieldCheck, 
  CheckCircle2, AlertTriangle, ArrowRight, BarChart3, Mail, Layers 
} from "lucide-react";

export default function NexaCRMDashboard() {
  const [activeTab, setActiveTab] = useState<"overview" | "leads" | "deals" | "ai">("overview");

  return (
    <div className="flex h-screen overflow-hidden bg-slate-950 text-slate-100">
      {/* Sidebar */}
      <aside className="w-64 border-r border-slate-800 bg-slate-900/60 p-4 flex flex-col justify-between">
        <div>
          <div className="flex items-center gap-3 px-2 py-3 mb-6">
            <div className="h-9 w-9 rounded-xl bg-indigo-600 flex items-center justify-center font-bold text-white shadow-lg shadow-indigo-500/30">
              N
            </div>
            <div>
              <h1 className="font-bold tracking-tight text-white">NexaCRM</h1>
              <p className="text-xs text-indigo-400 font-medium">Enterprise AI Edition</p>
            </div>
          </div>

          <nav className="space-y-1">
            {[
              { id: "overview", label: "Executive Dashboard", icon: BarChart3 },
              { id: "leads", label: "Lead Intelligence", icon: Users },
              { id: "deals", label: "Sales Pipeline", icon: TrendingUp },
              { id: "ai", label: "AI Co-Pilot & Agents", icon: Bot },
            ].map((item) => {
              const Icon = item.icon;
              const isActive = activeTab === item.id;
              return (
                <button
                  key={item.id}
                  onClick={() => setActiveTab(item.id as any)}
                  className={`w-full flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                    isActive 
                      ? "bg-indigo-600 text-white shadow-md shadow-indigo-600/30" 
                      : "text-slate-400 hover:text-slate-200 hover:bg-slate-800/60"
                  }`}
                >
                  <Icon className="h-4 w-4" />
                  {item.label}
                </button>
              );
            })}
          </nav>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/90 p-3">
          <div className="flex items-center gap-2 text-xs text-emerald-400 mb-1">
            <ShieldCheck className="h-3.5 w-3.5" /> Tenant Isolated
          </div>
          <p className="text-xs font-semibold text-slate-300">ElevateIQ Softtech</p>
          <p className="text-[10px] text-slate-500">Org ID: 11111111-1111...</p>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 overflow-y-auto p-8">
        <header className="flex justify-between items-center mb-8">
          <div>
            <h2 className="text-2xl font-bold text-white tracking-tight">
              {activeTab === "overview" && "Executive Sales Overview"}
              {activeTab === "leads" && "Lead Management & AI Scoring"}
              {activeTab === "deals" && "Pipeline & Kanban Board"}
              {activeTab === "ai" && "AI Sales Analyst & Co-Pilot"}
            </h2>
            <p className="text-sm text-slate-400">Live operational data from ElevateIQ Softtech workspace</p>
          </div>
          <div className="flex items-center gap-3">
            <button className="px-4 py-2 bg-indigo-600 hover:bg-indigo-500 text-white rounded-lg text-sm font-medium shadow-lg shadow-indigo-500/20 flex items-center gap-2">
              <Bot className="h-4 w-4" /> Ask AI Agent
            </button>
          </div>
        </header>

        {/* Metrics Grid */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-5 mb-8">
          {[
            { label: "Active Enterprise Leads", val: "142", sub: "+12% this month", icon: Users, color: "text-indigo-400" },
            { label: "Pipeline Deal Value", val: "₹6.30 Cr", sub: "18 Active Opportunities", icon: TrendingUp, color: "text-emerald-400" },
            { label: "Closed Won Revenue", val: "₹1.80 Cr", sub: "Q3 Target on track", icon: DollarSign, color: "text-amber-400" },
            { label: "Avg Customer Health", val: "85/100", sub: "High Retention Index", icon: ShieldCheck, color: "text-cyan-400" },
          ].map((m, idx) => {
            const Icon = m.icon;
            return (
              <div key={idx} className="rounded-xl border border-slate-800 bg-slate-900/50 p-5 shadow-sm">
                <div className="flex justify-between items-start mb-3">
                  <span className="text-xs font-medium text-slate-400">{m.label}</span>
                  <Icon className={`h-4 w-4 ${m.color}`} />
                </div>
                <div className="text-2xl font-bold text-white mb-1">{m.val}</div>
                <div className="text-xs text-slate-400">{m.sub}</div>
              </div>
            );
          })}
        </div>

        {/* Active View Content */}
        <div className="rounded-xl border border-slate-800 bg-slate-900/40 p-6">
          <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
            <Layers className="h-5 w-5 text-indigo-400" /> Active Deals & Risk Evaluation
          </h3>
          <div className="divide-y divide-slate-800">
            {[
              { name: "Bharat FinTech AI Platform License", company: "Bharat FinTech Solutions", amount: "₹45,00,000", stage: "Negotiation", risk: "Medium (Prompt Proposal Sync)", prob: 80 },
              { name: "Apex Cloud CRM Migration", company: "Apex Cloud Healthcare", amount: "₹18,00,000", stage: "Closed Won", risk: "Low (Active Contract)", prob: 100 },
              { name: "Indus Retail Automation Suite", company: "Indus Omnichannel Retail", amount: "₹28,50,000", stage: "Discovery", risk: "Low (Recent Demo)", prob: 40 },
            ].map((deal, i) => (
              <div key={i} className="py-4 flex items-center justify-between">
                <div>
                  <h4 className="font-medium text-white">{deal.name}</h4>
                  <p className="text-xs text-slate-400">{deal.company} • Stage: <span className="text-indigo-400">{deal.stage}</span></p>
                </div>
                <div className="text-right">
                  <p className="font-semibold text-white">{deal.amount}</p>
                  <p className="text-xs text-amber-400">{deal.risk}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </main>
    </div>
  );
}
