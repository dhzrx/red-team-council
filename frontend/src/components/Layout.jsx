import React from 'react';
import Sidebar from './Sidebar';

const Layout = ({ children, onNewSession }) => {
    return (
        <div className="min-h-screen bg-[#0f0f0f] text-gray-100 font-sans">
            <Sidebar onNewSession={onNewSession} />
            <div className="pl-64 min-h-screen">
                <main className="max-w-5xl mx-auto py-12 px-8">
                    {children}
                </main>
            </div>
        </div>
    );
};

export default Layout;
