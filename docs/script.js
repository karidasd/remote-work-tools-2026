const CATEGORY_ICONS = {
    'Communication': '💬',
    'Video': '📹',
    'Documentation': '📝',
    'Developer': '🧑‍💻',
    'Design': '🎨',
    'Productivity': '⏱️'
};

document.addEventListener('DOMContentLoaded', async () => {
    try {
        const res = await fetch('data/report.json?t=' + Date.now());
        if (!res.ok) throw new Error('Failed to load report');
        const data = await res.json();
        renderStats(data);
        renderCategories(data.categories);
    } catch (e) {
        console.error(e);
        document.getElementById('categories-grid').innerHTML =
            '<p style="color:var(--text-secondary);grid-column:1/-1;text-align:center;">Could not load data.</p>';
    }
});

function renderStats(data) {
    document.getElementById('stat-categories').textContent = data.total_categories;
    document.getElementById('stat-tools').textContent = data.total_tools;
}

function renderCategories(categories) {
    const grid = document.getElementById('categories-grid');
    grid.innerHTML = '';

    categories.forEach(cat => {
        const icon = Object.entries(CATEGORY_ICONS).find(([k]) => cat.title.includes(k));
        const emoji = icon ? icon[1] : '🔧';

        const card = document.createElement('div');
        card.className = 'category-card glass-card';
        card.innerHTML = `
            <h3>${emoji} ${cat.title}</h3>
            ${cat.subtitle ? `<div class="shift">→ ${cat.subtitle}</div>` : ''}
            <div class="tools-list">
                ${cat.tools.map(t => `<span class="tool-tag">${t}</span>`).join('')}
            </div>
        `;
        grid.appendChild(card);
    });
}
