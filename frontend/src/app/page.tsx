"use client";

import { useState } from "react";

export default function MissionControlDashboard() {
  const [autonomyMode, setAutonomyMode] = useState("AutoPilot");

  return (
    <div className="min-h-screen p-8 max-w-[1600px] mx-auto text-sm">
      {/* Header */}
      <header className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-black text-gradient uppercase tracking-wider">Mission Control</h1>
          <p className="text-gray-400 mt-1">Observable Agentic MLOps Platform</p>
        </div>
        <div className="flex gap-2 glass-panel p-2">
          {["Copilot", "Hybrid", "AutoPilot"].map((mode) => (
            <button
              key={mode}
              onClick={() => setAutonomyMode(mode)}
              className={`px-4 py-2 rounded-xl transition-all ${
                autonomyMode === mode
                  ? "bg-indigo-500 text-white shadow-[0_0_15px_rgba(99,102,241,0.5)]"
                  : "text-gray-400 hover:text-white"
              }`}
            >
              {mode}
            </button>
          ))}
        </div>
      </header>

      {/* Main Grid Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        
        {/* Left Col: Agents & Progress */}
        <div className="flex flex-col gap-6 lg:col-span-2">
          
          {/* Active Workflow Panel */}
          <div className="glass-panel p-6">
            <h2 className="text-xl font-semibold mb-6 flex items-center gap-3">
              <span className="w-2 h-2 rounded-full bg-green-500 animate-pulse"></span>
              Global Active Workflow: Fraud Detection Retraining
            </h2>
            
            <div className="space-y-6">
              <div>
                <div className="flex justify-between mb-2">
                  <span className="text-gray-300">Overall Progress</span>
                  <span className="text-indigo-400 font-mono">80%</span>
                </div>
                <div className="w-full bg-gray-800 rounded-full h-3">
                  <div className="bg-gradient-to-r from-indigo-500 to-purple-500 h-3 rounded-full w-[80%] shadow-[0_0_10px_rgba(99,102,241,0.5)]"></div>
                </div>
              </div>

              <div className="grid grid-cols-3 gap-4 text-xs font-mono">
                <div className="p-4 rounded-xl bg-white/[0.02] border border-white/5">
                  <span className="block text-gray-500 mb-1">Step</span>
                  <span className="text-white text-base">7 of 15</span>
                </div>
                <div className="p-4 rounded-xl bg-white/[0.02] border border-green-500/20">
                  <span className="block text-gray-500 mb-1">Status</span>
                  <span className="text-green-400 text-base flex items-center gap-2">
                    <span className="w-1.5 h-1.5 rounded-full bg-green-500 animate-pulse"></span>
                    Running
                  </span>
                </div>
                <div className="p-4 rounded-xl bg-white/[0.02] border border-white/5">
                  <span className="block text-gray-500 mb-1">Runtime</span>
                  <span className="text-white text-base">00:01:24</span>
                </div>
              </div>
            </div>
          </div>

          {/* Current Agent Execution Traces */}
          <div className="glass-panel p-6 flex-1 min-h-[300px]">
             <h2 className="text-lg font-semibold mb-4 text-gray-200">Execution Traces (Show Your Work)</h2>
             <div className="space-y-4 font-mono text-sm">
                <div className="flex items-start gap-4">
                  <span className="text-gray-500">[10:14:01]</span>
                  <div>
                    <p className="text-indigo-400 font-bold mb-1">ML Engineer Agent</p>
                    <p className="text-gray-300">Action: Hyperparameter Optimization</p>
                    <div className="mt-2 text-gray-400 pl-4 border-l border-white/10 space-y-1">
                      <p>➤ Inspecting schema...</p>
                      <p>➤ Running Random Forest baseline. Validation: 0.88 F1.</p>
                      <p className="text-yellow-400">➤ Triggering XGBoost GridSearchCV. Searching [n_estimators=(100, 200), max_depth=(5, 10)].</p>
                    </div>
                  </div>
                </div>
             </div>
          </div>
        </div>

        {/* Right Col: Mission Overview */}
        <div className="flex flex-col gap-6">
          
          {/* Agent Registry Health */}
          <div className="glass-panel p-6">
            <h2 className="text-lg font-semibold mb-4">Agent Health</h2>
            <div className="space-y-3 font-mono">
               <div className="flex justify-between items-center bg-white/[0.02] p-3 rounded-lg">
                 <span className="text-gray-300">✓ Data Agent</span>
                 <span className="text-green-400 text-xs bg-green-400/10 px-2 py-1 rounded">Idle</span>
               </div>
               <div className="flex justify-between items-center bg-white/[0.02] p-3 rounded-lg border border-indigo-500/30">
                 <span className="text-white font-bold">✓ ML Agent</span>
                 <span className="text-indigo-400 text-xs bg-indigo-400/10 px-2 py-1 rounded flex items-center gap-2">
                   <span className="w-1.5 h-1.5 rounded-full bg-indigo-500 animate-pulse"></span>
                   Running
                 </span>
               </div>
               <div className="flex justify-between items-center bg-white/[0.02] p-3 rounded-lg border border-yellow-500/20">
                 <span className="text-gray-300">⚠ QA Agent</span>
                 <span className="text-yellow-400 text-xs bg-yellow-400/10 px-2 py-1 rounded">Warning: Env</span>
               </div>
               <div className="flex justify-between items-center bg-white/[0.02] p-3 rounded-lg">
                 <span className="text-gray-300">✓ MLOps Agent</span>
                 <span className="text-gray-500 text-xs px-2 py-1 rounded">Offline</span>
               </div>
            </div>
          </div>

          {/* Live Event Stream */}
          <div className="glass-panel p-6 flex-1">
             <h2 className="text-lg font-semibold mb-4">A2A Event Stream</h2>
             <div className="space-y-3 font-mono text-xs">
                <div className="flex gap-3">
                  <span className="text-gray-500">[10:13:00]</span>
                  <span className="text-emerald-400 font-bold">DATA_READY</span>
                </div>
                <div className="flex gap-3">
                  <span className="text-gray-500">[10:13:10]</span>
                  <span className="text-indigo-400 font-bold">TRAINING_STARTED</span>
                </div>
             </div>
          </div>

          {/* Human IN THE LOOP GATE */}
          <div className="glass-panel border-pink-500/30 bg-pink-500/5 p-6 backdrop-blur-3xl">
            <h2 className="text-lg font-semibold mb-2 text-pink-400">Human-in-the-loop Gate</h2>
            <p className="text-sm text-gray-300 mb-4">
              Awaiting approval to finalize hyperparameter search boundary.
            </p>
            <div className="flex gap-3">
              <button className="flex-1 bg-pink-500 hover:bg-pink-600 text-white font-semibold py-2 rounded-xl transition-colors">
                Approve
              </button>
              <button className="flex-1 glass-button font-semibold py-2 rounded-xl transition-colors">
                Revise
              </button>
            </div>
          </div>

        </div>
      </div>
    </div>
  );
}
