import React from 'react';
import { ShieldAlert, History, PlusCircle, Clock } from 'lucide-react';
import { cn } from '../lib/utils';

const Sidebar = ({ onNewSession }) => {
    // Mock recent sessions
    const recentSessions = [
        "Q3 Marketing Strategy",
        "New Product Launch",
        "Hiring Process Revamp",
        "Competitor X Analysis",
        "Cloud Migration Plan"
    ];

    return (
        <div className="w-64 bg-[#161616] border-r border-[#2a2a2a] flex flex-col h-screen fixed left-0 top-0">
            {/* Header */}
            <div className="p-6 flex items-center gap-3 border-b border-[#2a2a2a]">
                <div className="w-8 h-8 bg-red-600 rounded-lg flex items-center justify-center">
                    <ShieldAlert className="w-5 h-5 text-white" />
                </div>
                <h1 className="font-bold text-gray-100 text-sm tracking-wide">Red Team Council</h1>
            </div>

            {/* Recent Sessions */}
            <div className="flex-1 overflow-y-auto py-6 px-4">
                <h2 className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-4 px-2">
                    Recent Sessions
                </h2>
                <div className="space-y-1">
                    {recentSessions.map((session, i) => (
                        <button
                            key={i}
                            className={cn(
                                "w-full flex items-center gap-3 px-3 py-2 text-sm rounded-md transition-colors",
                                i === 0 ? "bg-[#2a2a2a] text-white" : "text-gray-400 hover:bg-[#222] hover:text-gray-200"
                            )}
                        >
                            <History className="w-4 h-4 opacity-70" />
                            <span className="truncate">{session}</span>
                        </button>
                    ))}
                </div>
            </div>

            {/* Footer Actions */}
            <div className="p-4 border-t border-[#2a2a2a]">
                <button
                    onClick={onNewSession}
                    className="w-full flex items-center justify-center gap-2 bg-[#2a2a2a] hover:bg-[#333] text-white py-2 px-4 rounded-md transition-colors text-sm font-medium border border-[#3a3a3a]"
                >
                    <PlusCircle className="w-4 h-4" />
                    New Session
                </button>
            </div>
        </div>
    );
};

export default Sidebar;
