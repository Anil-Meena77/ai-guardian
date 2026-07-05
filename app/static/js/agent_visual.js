const AgentVisualizer = {
    timeout: null,
    
    show: function(agentName, reasoning, duration = 6000) {
        const visualizer = document.getElementById('agent-visualizer');
        const nameEl = document.getElementById('agent-name');
        const reasoningEl = document.getElementById('agent-reasoning');
        
        // Custom icons and colors for each AI Agent
        const icons = {
            'Timer': 'fa-stopwatch',
            'ContentCurator': 'fa-lightbulb',
            'SafetyGuardian': 'fa-shield-halved',
            'Analytics': 'fa-chart-pie',
            'BehaviorCoach': 'fa-heart',
            'Supervisor': 'fa-network-wired'
        };
        
        nameEl.innerText = agentName + ' Agent';
        reasoningEl.innerText = `"${reasoning}"`;
        
        const iconClass = icons[agentName] || 'fa-robot';
        document.getElementById('agent-avatar').innerHTML = `<i class="fa-solid ${iconClass} text-white"></i>`;
        
        // Show visualizer
        visualizer.classList.remove('hidden');
        
        // Allow display block to apply before running the slide-in transition
        setTimeout(() => {
            visualizer.classList.remove('translate-y-full');
        }, 20);
        
        if (this.timeout) clearTimeout(this.timeout);
        
        // Hide after duration
        this.timeout = setTimeout(() => {
            visualizer.classList.add('translate-y-full');
            setTimeout(() => { visualizer.classList.add('hidden'); }, 500); // Wait for transition
        }, duration);
    }
};
