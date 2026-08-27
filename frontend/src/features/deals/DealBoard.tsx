import React from "react";
import { Badge } from "@/components/ui/Badge";
import { DollarSign, Clock, ShieldAlert } from "lucide-react";

interface DealItem {
  id: string;
  name: string;
  amount: string;
  company: string;
  probability: number;
  risk: "low" | "medium" | "high";
}

const STAGES = [
  { id: "new_lead", label: "New Leads", color: "border-indigo-500" },
  { id: "discovery", label: "Discovery", color: "border-purple-500" },
  { id: "proposal", label: "Proposal Sent", color: "border-pink-500" },
  { id: "negotiation", label: "Negotiation", color: "border-amber-500" },
  { id: "closed_won", label: "Closed Won", color: "border-emerald-500" },
];

export const DealBoard: React.FC = () => {
  const deals: Record<string, DealItem[]> = {
    negotiation: [
      { id: "1", name: "AI Platform License", company: "Bharat FinTech Solutions", amount: "₹45,00,000", probability: 80, risk: "medium" },
    ],
    closed_won: [
      { id: "2", name: "CRM Migration & Cloud", company: "Apex Cloud Healthcare", amount: "₹18,00,000", probability: 100, risk: "low" },
    ],
    discovery: [
      { id: "3", name: "Omnichannel Automation", company: "Indus Retail Group", amount: "₹28,50,000", probability: 40, risk: "low" },
    ]
  };

  return (
    <div className="grid grid-cols-1 md:grid-cols-5 gap-4 overflow-x-auto pb-4">
      {STAGES.map((stg) => {
        const stageDeals = deals[stg.id] || [];
        return (
          <div key={stg.id} className="rounded-xl bg-slate-900/60 border border-slate-800 p-3 min-w-[260px]">
            <div className={`flex justify-between items-center pb-2 mb-3 border-b-2 ${stg.color}`}>
              <h4 className="text-xs font-semibold text-slate-300 uppercase tracking-wider">{stg.label}</h4>
              <span className="text-xs text-slate-500 font-bold">{stageDeals.length}</span>
            </div>
            
            <div className="space-y-3">
              {stageDeals.map((d) => (
                <div key={d.id} className="rounded-lg bg-slate-950/80 border border-slate-800/80 p-3.5 hover:border-indigo-500/50 cursor-grab transition-all shadow-sm">
                  <h5 className="font-semibold text-sm text-white line-clamp-1">{d.name}</h5>
                  <p className="text-xs text-slate-400 mb-2">{d.company}</p>
                  
                  <div className="flex justify-between items-center text-xs">
                    <span className="font-bold text-emerald-400">{d.amount}</span>
                    <Badge variant={d.risk === "high" ? "danger" : d.risk === "medium" ? "warning" : "success"}>
                      {d.probability}% Win
                    </Badge>
                  </div>
                </div>
              ))}
              {stageDeals.length === 0 && (
                <div className="py-8 text-center text-xs text-slate-600 border border-dashed border-slate-800 rounded-lg">
                  No active deals
                </div>
              )}
            </div>
          </div>
        );
      })}
    </div>
  );
};
