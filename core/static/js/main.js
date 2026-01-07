document.addEventListener('DOMContentLoaded', () => {
    // Independent initialization to prevent one failure from blocking others
    setTimeout(() => { try { initMap(); } catch (e) { console.error('Map failed:', e); } }, 0);
    setTimeout(() => { try { loadReports(); } catch (e) { console.error('Reports failed:', e); } }, 0);
    setTimeout(() => { try { loadNews(); } catch (e) { console.error('News failed:', e); } }, 0);
    setTimeout(() => { try { loadAnalytics(); } catch (e) { console.error('Analytics failed:', e); } }, 0);
});

let map;

function initMap() {
    if (typeof L === 'undefined') {
        document.getElementById('map').innerHTML = '<div class="text-danger text-center p-5"><h3>Error: Leaflet JS failed to load.</h3><p>Please check your internet connection.</p></div>';
        return;
    }

    // Define Layers
    const osm = L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; OpenStreetMap',
        maxZoom: 19
    });

    const dark = L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png', {
        attribution: '&copy; CartoDB',
        subdomains: 'abcd',
        maxZoom: 19
    });

    // Initialize Map with OSM (Light) by default for visibility safety
    map = L.map('map', {
        center: [20, 0],
        zoom: 2,
        layers: [osm] // Default to Light mode to ensure visibility
    });

    // Add Layer Control
    const baseMaps = {
        "Light Map (OSM)": osm,
        "Dark Map (Geo-Intel)": dark
    };
    L.control.layers(baseMaps).addTo(map);

    // Force resize to prevent grey screen
    setTimeout(() => {
        map.invalidateSize();
    }, 1000);
}

async function loadReports() {
    try {
        const verifiedRes = await fetch('/api/reports/verified/');
        const unverifiedRes = await fetch('/api/reports/unverified/');
        const verified = await verifiedRes.json();
        const unverified = await unverifiedRes.json();

        const container = document.getElementById('verified-reports-container');
        container.innerHTML = '';

        verified.forEach(report => {
            const severityColor = getSeverityColor(report.severity);
            const item = `
                <div class="border-bottom border-secondary py-2">
                    <div class="d-flex justify-content-between">
                        <strong class="text-white">${report.title}</strong>
                        <span class="badge" style="background-color: ${severityColor}">${report.severity}</span>
                    </div>
                    <small class="text-muted"><i class="bi bi-geo-alt"></i> ${report.latitude.toFixed(2)}, ${report.longitude.toFixed(2)} | ${new Date(report.timestamp).toLocaleDateString()}</small>
                    <p class="mb-0 small text-secondary-light mt-1">${report.summary}</p>
                </div>
            `;
            container.innerHTML += item;

            // Add Map Marker
            const circle = L.circleMarker([report.latitude, report.longitude], {
                color: severityColor,
                fillColor: severityColor,
                fillOpacity: 0.8,
                radius: 6 // Smaller radius for world view
            }).addTo(map);

            circle.bindPopup(`<b>${report.title}</b><br>Severity: ${report.severity}<br>${report.summary}`);
        });

        if (unverified.length > 0) {
            unverified.forEach(report => {
                L.circleMarker([report.latitude, report.longitude], {
                    color: '#ffffff',
                    dashArray: '5, 5',
                    fillColor: 'transparent',
                    radius: 6
                }).addTo(map).bindPopup(`<b>AI Scanned: ${report.title}</b><br>(Unverified)`);
            });
        }

        if (verified.length === 0) container.innerHTML = '<p class="text-muted text-center">No active verified reports.</p>';

    } catch (e) {
        console.error("Error loading reports:", e);
        document.getElementById('verified-reports-container').innerHTML = '<p class="text-danger">Failed to load reports.</p>';
    }
}

async function loadNews() {
    try {
        const res = await fetch('/news/api/news/');
        const news = await res.json();
        const container = document.getElementById('news-container');
        container.innerHTML = '';

        if (news.length === 0) {
            container.innerHTML = '<p class="text-muted text-center">No recent news.</p>';
            return;
        }

        news.forEach(item => {
            const el = `
                <div class="border-bottom border-secondary py-2">
                    <a href="${item.link}" target="_blank" class="text-decoration-none text-info fw-bold">${item.title}</a>
                    <div class="d-flex justify-content-between small text-muted mt-1">
                        <span>${item.source}</span>
                        <span>${new Date(item.timestamp).toLocaleDateString()}</span>
                    </div>
                </div>
            `;
            container.innerHTML += el;
        });

    } catch (e) {
        console.error("Error loading news:", e);
        document.getElementById('news-container').innerHTML = '<p class="text-danger">Failed to load news.</p>';
    }
}

async function loadAnalytics() {
    const ctxFreq = document.getElementById('freqChart').getContext('2d');
    new Chart(ctxFreq, {
        type: 'line',
        data: {
            labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
            datasets: [{
                label: 'Disasters',
                data: [12, 19, 3, 5, 2],
                borderColor: '#0ea5e9',
                tension: 0.4
            }]
        },
        options: { plugins: { legend: { display: false } }, scales: { x: { display: false }, y: { display: false } } }
    });

    const ctxSev = document.getElementById('severityChart').getContext('2d');
    new Chart(ctxSev, {
        type: 'doughnut',
        data: {
            labels: ['High', 'Med', 'Low'],
            datasets: [{
                data: [35, 45, 20],
                backgroundColor: ['#ef4444', '#f97316', '#3b82f6'],
                borderWidth: 0
            }]
        },
        options: { plugins: { legend: { display: false } }, cutout: '70%' }
    });

    try {
        const riskRes = await fetch('/analytics/api/risk/');
        const risk = await riskRes.json();
        document.getElementById('risk-val').textContent = risk.probability + '%';
        document.getElementById('risk-txt').textContent = risk.level;
    } catch (e) { }

    try {
        const regResReal = await fetch('/analytics/api/region/');
        const regions = await regResReal.json();
        if (regions.length > 0) document.getElementById('region-stat').textContent = regions[0].region;
    } catch (e) { }
}

function getSeverityColor(sev) {
    if (sev === 'HIGH') return '#ef4444';
    if (sev === 'MEDIUM') return '#f97316';
    return '#3b82f6';
}
