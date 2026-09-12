import { Badge } from '@/components/ui/Badge';

interface Factor { label: string; weight: number; impact: string; }

export function LeadScoreExplain({ score, factors }: { score: number; factors: Factor[] }) {
  const confidence = score > 80 ? 'high' : score > 50 ? 'medium' : 'low';
  return (
    <div className="p-4 rounded-lg border">
      <div className="flex justify-between"><span>Score: {score}</span><Badge>{confidence}</Badge></div>
      <ul className="mt-3 space-y-2">
        {factors.map(f => (
          <li key={f.label} className="flex justify-between text-sm"><span>{f.label}</span><span className="text-muted-foreground">{f.weight} • {f.impact}</span></li>
        ))}
      </ul>
    </div>
  );
}
