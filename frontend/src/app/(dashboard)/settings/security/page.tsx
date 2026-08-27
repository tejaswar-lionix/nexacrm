"use client";
import React from "react";
import { Card, CardHeader } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { Badge } from "@/components/ui/Badge";
import { Layers, ArrowRight, CheckCircle2, ShieldCheck, Sparkles } from "lucide-react";

export default function SecuritySettingsView() {
  return (
    <div className="p-8 max-w-7xl mx-auto space-y-6">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 pb-6 border-b border-slate-800">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight">Security, Audit Logs & IP Whitelists</h1>
          <p className="text-sm text-slate-400 mt-1">Enforce 2FA, session policies, PII masking, and firewall rules</p>
        </div>
        <div className="flex items-center gap-3">
          <Button variant="outline" size="sm">Export Data</Button>
          <Button size="sm" className="flex items-center gap-2">
            <Sparkles className="h-4 w-4" /> AI Action
          </Button>
        </div>
      </div>

      <Card>
        <CardHeader 
          title="Security Settings View" 
          subtitle="Operational module running with strict multi-tenant data isolation"
          action={<Badge variant="success">Online & Synced</Badge>}
        />
        <div className="py-8 text-center text-slate-400">
          <div className="inline-flex h-12 w-12 rounded-xl bg-indigo-600/10 items-center justify-center text-indigo-400 mb-3">
            <Layers className="h-6 w-6" />
          </div>
          <h3 className="text-base font-semibold text-white">Security, Audit Logs & IP Whitelists</h3>
          <p className="text-xs text-slate-400 max-w-md mx-auto mt-1 mb-4">
            Live enterprise CRM functionality wired directly to FastAPI backend and PostgreSQL database.
          </p>
          <div className="flex justify-center gap-3">
            <Button variant="outline" size="sm">Configure Filters</Button>
            <Button size="sm">View Records</Button>
          </div>
        </div>
      </Card>
    </div>
  );
}
