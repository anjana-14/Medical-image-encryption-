import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from '@/components/ui/tooltip';
import { HelpCircle } from 'lucide-react';

interface Parameters {
  seed: string;
  r: string;
  key: string;
}

interface ParameterFormProps {
  parameters: Parameters;
  setParameters: (params: Parameters) => void;
}

export default function ParameterForm({ parameters, setParameters }: ParameterFormProps) {
  return (
    <div className="space-y-4">
      <div className="grid md:grid-cols-2 gap-4">
        {/* Seed Parameter */}
        <div className="space-y-2">
          <div className="flex items-center gap-2">
            <Label htmlFor="seed" className="text-white">Seed (x₀)</Label>
            <TooltipProvider>
              <Tooltip>
                <TooltipTrigger>
                  <HelpCircle className="w-4 h-4 text-slate-400" />
                </TooltipTrigger>
                <TooltipContent className="bg-slate-800 border-slate-700 text-white max-w-xs">
                  <p>Initial value for the logistic map. Must be between 0 and 1 (exclusive).</p>
                  <p className="mt-1 text-xs text-slate-400">Example: 0.5, 0.7, 0.123</p>
                </TooltipContent>
              </Tooltip>
            </TooltipProvider>
          </div>
          <Input
            id="seed"
            type="number"
            step="0.001"
            min="0.001"
            max="0.999"
            value={parameters.seed}
            onChange={(e) => setParameters({ ...parameters, seed: e.target.value })}
            className="bg-slate-900 border-slate-700 text-white"
            placeholder="0.5"
          />
        </div>

        {/* R Parameter */}
        <div className="space-y-2">
          <div className="flex items-center gap-2">
            <Label htmlFor="r" className="text-white">Chaos Parameter (r)</Label>
            <TooltipProvider>
              <Tooltip>
                <TooltipTrigger>
                  <HelpCircle className="w-4 h-4 text-slate-400" />
                </TooltipTrigger>
                <TooltipContent className="bg-slate-800 border-slate-700 text-white max-w-xs">
                  <p>Controls the chaotic behavior. Must be between 3.5 and 4.0 for strong chaos.</p>
                  <p className="mt-1 text-xs text-slate-400">Recommended: 3.9 for maximum chaos</p>
                </TooltipContent>
              </Tooltip>
            </TooltipProvider>
          </div>
          <Input
            id="r"
            type="number"
            step="0.01"
            min="3.5"
            max="4.0"
            value={parameters.r}
            onChange={(e) => setParameters({ ...parameters, r: e.target.value })}
            className="bg-slate-900 border-slate-700 text-white"
            placeholder="3.9"
          />
        </div>
      </div>

      {/* Key Parameter */}
      <div className="space-y-2">
        <div className="flex items-center gap-2">
          <Label htmlFor="key" className="text-white">Encryption Key</Label>
          <TooltipProvider>
            <Tooltip>
              <TooltipTrigger>
                <HelpCircle className="w-4 h-4 text-slate-400" />
              </TooltipTrigger>
              <TooltipContent className="bg-slate-800 border-slate-700 text-white max-w-xs">
                <p>Secret key for XOR diffusion. Must be at least 4 characters.</p>
                <p className="mt-1 text-xs text-slate-400">Keep this secure! You'll need it for decryption.</p>
              </TooltipContent>
            </Tooltip>
          </TooltipProvider>
        </div>
        <Input
          id="key"
          type="password"
          value={parameters.key}
          onChange={(e) => setParameters({ ...parameters, key: e.target.value })}
          className="bg-slate-900 border-slate-700 text-white"
          placeholder="Enter encryption key (min 4 characters)"
          minLength={4}
        />
      </div>

      {/* Mathematical Formula Display */}
      <div className="bg-slate-900/50 border border-slate-700 rounded-lg p-4">
        <p className="text-xs text-slate-400 mb-2">Logistic Map Formula:</p>
        <code className="text-blue-400 font-mono text-sm">
          x(n+1) = r × x(n) × (1 - x(n))
        </code>
      </div>
    </div>
  );
}