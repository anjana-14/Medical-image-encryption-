import { useState } from 'react';
import HeroSection from '@/components/HeroSection';
import EncryptionPanel from '@/components/EncryptionPanel';
import DecryptionPanel from '@/components/DecryptionPanel';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';

export default function Index() {
  const [activeTab, setActiveTab] = useState('encrypt');

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950">
      {/* Header */}
      <header className="border-b border-slate-800 bg-slate-900/50 backdrop-blur-sm sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-blue-500 rounded-lg flex items-center justify-center">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
                </svg>
              </div>
              <div>
                <h1 className="text-xl font-bold text-white">Medical Image Encryption</h1>
                <p className="text-xs text-slate-400">Chaotic Shuffling & XOR Diffusion</p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <span className="px-3 py-1 bg-emerald-500/10 text-emerald-400 text-sm rounded-full border border-emerald-500/20">
                Secure
              </span>
            </div>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <HeroSection />

      {/* Main Content */}
      <div className="container mx-auto px-4 py-12">
        <Tabs value={activeTab} onValueChange={setActiveTab} className="w-full">
          <TabsList className="grid w-full max-w-md mx-auto grid-cols-2 bg-slate-800/50 border border-slate-700">
            <TabsTrigger value="encrypt" className="data-[state=active]:bg-blue-500 data-[state=active]:text-white">
              Encrypt Image
            </TabsTrigger>
            <TabsTrigger value="decrypt" className="data-[state=active]:bg-blue-500 data-[state=active]:text-white">
              Decrypt Image
            </TabsTrigger>
          </TabsList>

          <TabsContent value="encrypt" className="mt-8">
            <EncryptionPanel />
          </TabsContent>

          <TabsContent value="decrypt" className="mt-8">
            <DecryptionPanel />
          </TabsContent>
        </Tabs>
      </div>

      {/* Footer */}
      <footer className="border-t border-slate-800 bg-slate-900/50 mt-20">
        <div className="container mx-auto px-4 py-8">
          <div className="text-center text-slate-400 text-sm">
            <p>Medical Image Encryption System using Lightweight Chaotic Shuffling and XOR Diffusion</p>
            <p className="mt-2 text-xs">Built with React, TypeScript, Flask, and NumPy</p>
          </div>
        </div>
      </footer>
    </div>
  );
}