import React, { useState } from 'react';

const ThesisInput = ({ onNext }) => {
    const [thesis, setThesis] = useState('');
    const [context, setContext] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (thesis.trim()) {
            onNext({ thesis, context });
        }
    };

    return (
        <div className="max-w-4xl mx-auto p-6 bg-white rounded-lg shadow-md">
            <h2 className="text-2xl font-bold mb-4 text-gray-800">Stage 1: Thesis Input</h2>
            <form onSubmit={handleSubmit}>
                <div className="mb-6">
                    <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="thesis">
                        The Thesis
                    </label>
                    <p className="text-sm text-gray-500 mb-2">The idea, plan, or decision you want to stress-test.</p>
                    <textarea
                        id="thesis"
                        className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline h-32"
                        value={thesis}
                        onChange={(e) => setThesis(e.target.value)}
                        placeholder="e.g., We should pivot our entire strategy to focus on enterprise sales..."
                        required
                    />
                </div>

                <div className="mb-6">
                    <label className="block text-gray-700 text-sm font-bold mb-2" htmlFor="context">
                        Context (Optional)
                    </label>
                    <p className="text-sm text-gray-500 mb-2">Background information, constraints, goals.</p>
                    <textarea
                        id="context"
                        className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline h-24"
                        value={context}
                        onChange={(e) => setContext(e.target.value)}
                        placeholder="e.g., We have 6 months of runway left and our current B2C growth is stalling..."
                    />
                </div>

                <div className="flex justify-end">
                    <button
                        type="submit"
                        className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline transition duration-150 ease-in-out"
                    >
                        Next: Select Techniques
                    </button>
                </div>
            </form>
        </div>
    );
};

export default ThesisInput;
