import pypdfium2 as pdfium
import os
import zipfile

os.makedirs("portfolio_site/assets", exist_ok=True)

# Render specific showcase pages from PORT (2).pdf (0-indexed: page 3=4, page 4=5, page 5=6, page 6=7)
pdf_port = pdfium.PdfDocument("PORT (2).pdf")
pages_to_extract = {
    3: "the-first-dawn.png",
    4: "lentera-festival.png",
    6: "catfish-packaging.png",
    5: "stage-archive.png"
}

for page_idx, filename in pages_to_extract.items():
    page = pdf_port[page_idx]
    bitmap = page.render(scale=2.0)
    pil_image = bitmap.to_pil()
    pil_image.save(f"portfolio_site/assets/{filename}")

html_content = """<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Richard Adriel Wong — Creative Strategist & Visual Designer</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        obsidian: '#0A0A0A',
                        charcoal: '#121212',
                        surface: '#181818',
                        gold: '#D4AF37',
                        goldMuted: '#9E822B',
                        ivory: '#F5F3EE',
                        ash: '#8E8E93'
                    },
                    fontFamily: {
                        serif: ['"Cormorant Garamond"', 'Georgia', 'serif'],
                        sans: ['"Plus Jakarta Sans"', 'sans-serif'],
                    }
                }
            }
        }
    </script>
    <style>
        body {
            background-color: #0A0A0A;
            color: #F5F3EE;
            font-family: 'Plus Jakarta Sans', sans-serif;
            overflow-x: hidden;
        }
        .gold-gradient {
            background: linear-gradient(135deg, #F3E5AB 0%, #D4AF37 50%, #9E822B 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .glass-nav {
            background: rgba(10, 10, 10, 0.85);
            backdrop-filter: blur(12px);
            border-bottom: 1px solid rgba(212, 175, 55, 0.15);
        }
        .luxury-card {
            background: #121212;
            border: 1px solid rgba(255, 255, 255, 0.06);
            transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .luxury-card:hover {
            border-color: rgba(212, 175, 55, 0.45);
            transform: translateY(-4px);
            box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.7);
        }
        .modal-backdrop {
            background: rgba(5, 5, 5, 0.92);
            backdrop-filter: blur(8px);
        }
    </style>
</head>
<body class="antialiased selection:bg-gold selection:text-obsidian">

    <!-- Navigation -->
    <nav class="fixed top-0 w-full z-50 glass-nav">
        <div class="max-w-6xl mx-auto px-6 py-4 flex justify-between items-center">
            <a href="#" class="font-serif text-xl tracking-[0.2em] uppercase text-ivory font-semibold">
                R.A.W<span class="text-gold">.</span>
            </a>
            <div class="hidden md:flex space-x-8 text-xs tracking-[0.18em] uppercase text-ash">
                <a href="#about" class="hover:text-gold transition-colors">Profile</a>
                <a href="#works" class="hover:text-gold transition-colors">Selected Works</a>
                <a href="#experience" class="hover:text-gold transition-colors">Experience</a>
                <a href="#contact" class="hover:text-gold transition-colors">Contact</a>
            </div>
            <a href="https://wa.me/6285161141250" target="_blank" class="text-xs tracking-[0.15em] uppercase border border-gold/50 text-gold px-4 py-2 hover:bg-gold hover:text-obsidian transition-all duration-300">
                Inquire Now
            </a>
        </div>
    </nav>

    <!-- Hero Section -->
    <header class="min-h-screen flex items-center justify-center relative px-6 pt-20">
        <div class="absolute inset-0 bg-[radial-gradient(circle_at_center,rgba(212,175,55,0.06)_0%,transparent_65%)] pointer-events-none"></div>
        <div class="max-w-4xl mx-auto text-center z-10">
            <p class="text-xs md:text-sm tracking-[0.35em] uppercase text-gold mb-6">
                Jakarta, Indonesia  •  Est. 2025
            </p>
            <h1 class="font-serif text-5xl md:text-7xl lg:text-8xl font-normal tracking-tight leading-[1.05] mb-6">
                Richard Adriel <span class="italic gold-gradient">Wong</span>
            </h1>
            <p class="text-xs md:text-sm tracking-[0.25em] uppercase text-ash mb-8">
                Creative Strategist  |  Visual Designer  |  Management
            </p>
            <p class="font-serif italic text-xl md:text-2xl text-ivory/80 max-w-2xl mx-auto leading-relaxed mb-12">
                "Transforming ideas into meaningful visual experiences—where structured management meets high-impact visual storytelling."
            </p>
            <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
                <a href="#works" class="w-full sm:w-auto px-8 py-3.5 bg-gold text-obsidian text-xs font-semibold tracking-[0.2em] uppercase hover:bg-ivory transition-colors duration-300">
                    Explore Portfolio
                </a>
                <a href="#contact" class="w-full sm:w-auto px-8 py-3.5 border border-white/20 text-ivory text-xs tracking-[0.2em] uppercase hover:border-gold hover:text-gold transition-colors duration-300">
                    Get In Touch
                </a>
            </div>
        </div>
    </header>

    <!-- Executive Profile -->
    <section id="about" class="py-24 px-6 border-t border-white/5">
        <div class="max-w-6xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-12 items-start">
            <div class="lg:col-span-4">
                <span class="text-xs tracking-[0.25em] uppercase text-gold block mb-3">01 / Profile</span>
                <h2 class="font-serif text-3xl md:text-4xl font-normal">Discipline Meets<br><span class="italic text-ash">Visual Craft.</span></h2>
            </div>
            <div class="lg:col-span-8 space-y-6 text-ivory/80 font-light leading-relaxed text-base md:text-lg">
                <p>
                    A multidisciplinary creative and management-driven individual based in Jakarta. Experienced in leading media production, institutional branding, event visual direction, and organizational leadership.
                </p>
                <p>
                    Through graphic design, video editing, and visual documentation, every piece is engineered to be more than surface aesthetics—built with discipline, detail, and strategic clarity to communicate messages effectively and leave a lasting impression.
                </p>
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-6 pt-8 border-t border-white/10">
                    <div>
                        <span class="block font-serif text-2xl text-gold">Ps / Lr / Pr</span>
                        <span class="text-xs tracking-wider uppercase text-ash">Adobe Suite</span>
                    </div>
                    <div>
                        <span class="block font-serif text-2xl text-gold">Branding</span>
                        <span class="text-xs tracking-wider uppercase text-ash">Identity & Print</span>
                    </div>
                    <div>
                        <span class="block font-serif text-2xl text-gold">3 Languages</span>
                        <span class="text-xs tracking-wider uppercase text-ash">ID / EN / AR</span>
                    </div>
                    <div>
                        <span class="block font-serif text-2xl text-gold">Leadership</span>
                        <span class="text-xs tracking-wider uppercase text-ash">Media & Operations</span>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Curated Works -->
    <section id="works" class="py-24 px-6 bg-charcoal/50 border-t border-white/5">
        <div class="max-w-6xl mx-auto">
            <div class="flex flex-col md:flex-row md:items-end justify-between mb-16">
                <div>
                    <span class="text-xs tracking-[0.25em] uppercase text-gold block mb-3">02 / Selected Works</span>
                    <h2 class="font-serif text-3xl md:text-5xl font-normal">Curated Archive</h2>
                </div>
                <div class="flex flex-wrap gap-2 mt-6 md:mt-0" id="filter-buttons">
                    <button onclick="filterWorks('all', this)" class="filter-btn active px-4 py-1.5 text-xs tracking-widest uppercase border border-gold bg-gold text-obsidian">All</button>
                    <button onclick="filterWorks('branding', this)" class="filter-btn px-4 py-1.5 text-xs tracking-widest uppercase border border-white/15 text-ash hover:border-gold hover:text-gold transition">Branding</button>
                    <button onclick="filterWorks('campaign', this)" class="filter-btn px-4 py-1.5 text-xs tracking-widest uppercase border border-white/15 text-ash hover:border-gold hover:text-gold transition">Key Visuals</button>
                    <button onclick="filterWorks('photography', this)" class="filter-btn px-4 py-1.5 text-xs tracking-widest uppercase border border-white/15 text-ash hover:border-gold hover:text-gold transition">Photography</button>
                </div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-8" id="works-grid">
                <!-- Project 1 -->
                <article class="luxury-card overflow-hidden flex flex-col justify-between work-item" data-category="branding">
                    <div>
                        <div class="h-64 overflow-hidden bg-surface border-b border-white/5">
                            <img src="assets/the-first-dawn.png" alt="The First Dawn" class="w-full h-full object-cover object-top hover:scale-105 transition-transform duration-700">
                        </div>
                        <div class="p-8">
                            <div class="flex justify-between items-center mb-4">
                                <span class="text-[11px] tracking-[0.2em] uppercase text-gold">Brand Identity & Merch</span>
                                <span class="text-xs text-ash font-serif italic">2025</span>
                            </div>
                            <h3 class="font-serif text-2xl md:text-3xl mb-3 text-ivory">The First Dawn — Vanguard Generation</h3>
                            <p class="text-sm text-ash font-light leading-relaxed">
                                End-to-end graduation branding and commemorative merchandise suite for Ma'had At-Tadzkir Nur Ghazali (Class of 2025). Luxury black-and-gold invitation cards, custom canvas tote bags, and ceramic mugs.
                            </p>
                        </div>
                    </div>
                    <div class="px-8 pb-8 pt-4 border-t border-white/5 flex justify-between items-center">
                        <span class="text-[11px] tracking-wider uppercase text-ivory/60">Print • Packaging • Typography</span>
                        <button onclick="openModal('The First Dawn — Vanguard Generation', 'Brand Identity & Commemorative Merchandise (2025)', 'Designed as appreciation gifts for honorable guests and graduates of Class of 2025 at Ma\\'had At-Tadzkir Nur Ghazali. Included gold-foil style black invitation cards, custom tote bags, and ceramic mugs reflecting six years of collective resilience and achievement.', 'assets/the-first-dawn.png')" class="text-xs tracking-[0.15em] uppercase text-gold hover:underline">
                            Inspect →
                        </button>
                    </div>
                </article>

                <!-- Project 2 -->
                <article class="luxury-card overflow-hidden flex flex-col justify-between work-item" data-category="campaign">
                    <div>
                        <div class="h-64 overflow-hidden bg-surface border-b border-white/5">
                            <img src="assets/lentera-festival.png" alt="Lentera Festival VIXXI" class="w-full h-full object-cover object-top hover:scale-105 transition-transform duration-700">
                        </div>
                        <div class="p-8">
                            <div class="flex justify-between items-center mb-4">
                                <span class="text-[11px] tracking-[0.2em] uppercase text-gold">Key Visual & Digital Manipulation</span>
                                <span class="text-xs text-ash font-serif italic">2024 – 2025</span>
                            </div>
                            <h3 class="font-serif text-2xl md:text-3xl mb-3 text-ivory">Lentera Festival VIXXI & Event Series</h3>
                            <p class="text-sm text-ash font-light leading-relaxed">
                                Lead visual direction and promotional poster campaigns for major institutional festivals, sports championships (Valor), and cultural assemblies with dynamic photo compositing.
                            </p>
                        </div>
                    </div>
                    <div class="px-8 pb-8 pt-4 border-t border-white/5 flex justify-between items-center">
                        <span class="text-[11px] tracking-wider uppercase text-ivory/60">Photoshop • Compositing • Campaign</span>
                        <button onclick="openModal('Lentera Festival VIXXI & Event Series', 'Lead Key Visual & Promotional Direction (2024–2025)', 'Comprehensive poster and digital campaign series covering Lentera Festival VIXXI, Valor Sports Competition, Jejak Juang Persaudaraan, and seasonal institutional announcements. Engineered for maximum visual impact across print banners and social feeds.', 'assets/lentera-festival.png')" class="text-xs tracking-[0.15em] uppercase text-gold hover:underline">
                            Inspect →
                        </button>
                    </div>
                </article>

                <!-- Project 3 -->
                <article class="luxury-card overflow-hidden flex flex-col justify-between work-item" data-category="branding">
                    <div>
                        <div class="h-64 overflow-hidden bg-surface border-b border-white/5">
                            <img src="assets/catfish-packaging.png" alt="Premium Catfish Powder" class="w-full h-full object-cover object-center hover:scale-105 transition-transform duration-700">
                        </div>
                        <div class="p-8">
                            <div class="flex justify-between items-center mb-4">
                                <span class="text-[11px] tracking-[0.2em] uppercase text-gold">Commercial Packaging</span>
                                <span class="text-xs text-ash font-serif italic">2025</span>
                            </div>
                            <h3 class="font-serif text-2xl md:text-3xl mb-3 text-ivory">Premium Catfish Powder — Retail Pouch</h3>
                            <p class="text-sm text-ash font-light leading-relaxed">
                                Commercial 250g pouch packaging concept for a hygienic, high-protein nutritional food product. Balanced clear industrial legibility with gold-accented retail shelf appeal.
                            </p>
                        </div>
                    </div>
                    <div class="px-8 pb-8 pt-4 border-t border-white/5 flex justify-between items-center">
                        <span class="text-[11px] tracking-wider uppercase text-ivory/60">Product Mockup • Retail Design</span>
                        <button onclick="openModal('Premium Catfish Powder — Retail Pouch', 'Commercial Packaging Concept (250g)', 'Designed a retail-ready stand-up pouch emphasizing hygiene, high protein content, and nutritional versatility, elevated with a gold-tier brand badge to position the product in premium consumer segments.', 'assets/catfish-packaging.png')" class="text-xs tracking-[0.15em] uppercase text-gold hover:underline">
                            Inspect →
                        </button>
                    </div>
                </article>

                <!-- Project 4 -->
                <article class="luxury-card overflow-hidden flex flex-col justify-between work-item" data-category="photography">
                    <div>
                        <div class="h-64 overflow-hidden bg-surface border-b border-white/5">
                            <img src="assets/stage-archive.png" alt="Stage and Cultural Archive" class="w-full h-full object-cover object-top hover:scale-105 transition-transform duration-700">
                        </div>
                        <div class="p-8">
                            <div class="flex justify-between items-center mb-4">
                                <span class="text-[11px] tracking-[0.2em] uppercase text-gold">Visual Journalism & Color Grading</span>
                                <span class="text-xs text-ash font-serif italic">2023 – 2026</span>
                            </div>
                            <h3 class="font-serif text-2xl md:text-3xl mb-3 text-ivory">Stage, Cultural & Documentary Archive</h3>
                            <p class="text-sm text-ash font-light leading-relaxed">
                                Curated event photography and multi-frame editorial layouts documenting theatrical performances, traditional arts, and formal institutional ceremonies across Rafah and At-Tadzkir.
                            </p>
                        </div>
                    </div>
                    <div class="px-8 pb-8 pt-4 border-t border-white/5 flex justify-between items-center">
                        <span class="text-[11px] tracking-wider uppercase text-ivory/60">Lightroom • Premiere Pro • Curation</span>
                        <button onclick="openModal('Stage, Cultural & Documentary Archive', 'Event Photography & Visual Documentation (2023–2026)', 'Directed photo and video coverage for large-scale stage productions, traditional dance performances, and academic milestones. Post-processed in Adobe Lightroom with cohesive cinematic color grading for official publications.', 'assets/stage-archive.png')" class="text-xs tracking-[0.15em] uppercase text-gold hover:underline">
                            Inspect →
                        </button>
                    </div>
                </article>
            </div>
        </div>
    </section>

    <!-- Experience & Leadership -->
    <section id="experience" class="py-24 px-6 border-t border-white/5">
        <div class="max-w-6xl mx-auto">
            <span class="text-xs tracking-[0.25em] uppercase text-gold block mb-3">03 / Leadership & Track Record</span>
            <h2 class="font-serif text-3xl md:text-5xl font-normal mb-16">Experience & Education</h2>

            <div class="space-y-12 border-l border-gold/30 pl-8 ml-2">
                <div class="relative">
                    <span class="w-3 h-3 rounded-full bg-gold absolute -left-[38.5px] top-1.5"></span>
                    <span class="text-xs tracking-[0.2em] uppercase text-gold">Apr 2025 – Apr 2026</span>
                    <h3 class="font-serif text-2xl text-ivory mt-1">Media Staff, Educator & Student Mentor</h3>
                    <p class="text-sm text-ash mb-4">Pondok Pesantren At Tadzkir Nur Ghazali — Tangerang</p>
                    <ul class="text-sm text-ivory/75 font-light space-y-2 list-disc list-inside">
                        <li>Directed visual documentation and designed promotional posters, flyers, and campaign assets for institutional events.</li>
                        <li>Delivered structured classroom instruction, academic assessments, and student character mentorship.</li>
                    </ul>
                </div>

                <div class="relative">
                    <span class="w-3 h-3 rounded-full bg-gold/60 absolute -left-[38.5px] top-1.5"></span>
                    <span class="text-xs tracking-[0.2em] uppercase text-gold">2023 – 2024</span>
                    <h3 class="font-serif text-2xl text-ivory mt-1">Head of Photography & Documentation Staff</h3>
                    <p class="text-sm text-ash mb-4">Organisasi Santri Pondok Pesantren Rafah</p>
                    <ul class="text-sm text-ivory/75 font-light space-y-2 list-disc list-inside">
                        <li>Managed institutional photo/video archives and produced visual publication materials for campus-wide events.</li>
                        <li>Awarded recognition for excellence in Photography & Documentation leadership.</li>
                    </ul>
                </div>

                <div class="relative">
                    <span class="w-3 h-3 rounded-full bg-white/30 absolute -left-[38.5px] top-1.5"></span>
                    <span class="text-xs tracking-[0.2em] uppercase text-ash">Academic Foundation</span>
                    <h3 class="font-serif text-2xl text-ivory mt-1">Management Undergraduate & Pesantren Alumni</h3>
                    <p class="text-sm text-ash">MNC University (Management) • Pondok Pesantren Rafah (2019–2025) • SD Cinta Kasih Tzu Chi</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Contact Footer -->
    <footer id="contact" class="py-24 px-6 bg-charcoal border-t border-gold/20">
        <div class="max-w-4xl mx-auto text-center">
            <span class="text-xs tracking-[0.25em] uppercase text-gold block mb-4">04 / Inquiries & Collaborations</span>
            <h2 class="font-serif text-4xl md:text-6xl font-normal mb-6">Let's Build Something <span class="italic gold-gradient">Timeless.</span></h2>
            <p class="text-ash font-light max-w-xl mx-auto mb-12 text-sm md:text-base">
                Available for brand identity projects, visual direction, event media management, and creative collaborations.
            </p>

            <div class="flex flex-wrap justify-center gap-4 mb-16">
                <a href="mailto:adrielchard14@gmail.com" class="px-6 py-3 bg-surface border border-white/10 hover:border-gold text-xs tracking-[0.2em] uppercase transition">
                    adrielchard14@gmail.com
                </a>
                <a href="https://wa.me/6285161141250" target="_blank" class="px-6 py-3 bg-surface border border-white/10 hover:border-gold text-xs tracking-[0.2em] uppercase transition">
                    WhatsApp: +62 851-6114-1250
                </a>
                <a href="https://instagram.com/richrd.ad" target="_blank" class="px-6 py-3 bg-surface border border-white/10 hover:border-gold text-xs tracking-[0.2em] uppercase transition">
                    IG: @richrd.ad
                </a>
                <a href="https://instagram.com/retentionrd_" target="_blank" class="px-6 py-3 bg-surface border border-white/10 hover:border-gold text-xs tracking-[0.2em] uppercase transition">
                    Archive: @retentionrd_
                </a>
            </div>

            <p class="text-[11px] tracking-[0.25em] uppercase text-ash/60">
                © 2026 Richard Adriel Wong  •  Jakarta, Indonesia
            </p>
        </div>
    </footer>

    <!-- Case Detail Modal -->
    <div id="project-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-6 modal-backdrop" onclick="if(event.target===this) closeModal()">
        <div class="bg-charcoal border border-gold/40 max-w-2xl w-full p-6 md:p-8 relative max-h-[90vh] overflow-y-auto">
            <button onclick="closeModal()" class="absolute top-5 right-5 text-ash hover:text-gold text-2xl leading-none">×</button>
            <span id="modal-sub" class="text-[11px] tracking-[0.2em] uppercase text-gold block mb-2"></span>
            <h3 id="modal-title" class="font-serif text-2xl md:text-3xl text-ivory mb-4"></h3>
            <div class="mb-5 border border-white/10 overflow-hidden bg-obsidian">
                <img id="modal-img" src="" alt="Preview" class="w-full max-h-80 object-contain mx-auto">
            </div>
            <p id="modal-desc" class="text-sm text-ivory/80 font-light leading-relaxed mb-6"></p>
            <div class="flex justify-end pt-4 border-t border-white/10">
                <button onclick="closeModal()" class="px-6 py-2 border border-gold/50 text-gold text-xs uppercase tracking-widest hover:bg-gold hover:text-obsidian transition">
                    Close Preview
                </button>
            </div>
        </div>
    </div>

    <script>
        function filterWorks(category, btnEl) {
            const items = document.querySelectorAll('.work-item');
            const buttons = document.querySelectorAll('.filter-btn');

            buttons.forEach(btn => {
                btn.classList.remove('bg-gold', 'text-obsidian', 'border-gold');
                btn.classList.add('border-white/15', 'text-ash');
            });
            btnEl.classList.add('bg-gold', 'text-obsidian', 'border-gold');
            btnEl.classList.remove('border-white/15', 'text-ash');

            items.forEach(item => {
                if (category === 'all' || item.dataset.category === category) {
                    item.style.display = 'flex';
                } else {
                    item.style.display = 'none';
                }
            });
        }

        function openModal(title, sub, desc, imgSrc) {
            document.getElementById('modal-title').textContent = title;
            document.getElementById('modal-sub').textContent = sub;
            document.getElementById('modal-desc').textContent = desc;
            document.getElementById('modal-img').src = imgSrc;
            const modal = document.getElementById('project-modal');
            modal.classList.remove('hidden');
            modal.classList.add('flex');
        }

        function closeModal() {
            const modal = document.getElementById('project-modal');
            modal.classList.add('hidden');
            modal.classList.remove('flex');
        }
    </script>
</body>
</html>
"""

with open("portfolio_site/index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

with zipfile.ZipFile("Richard_Adriel_Portfolio_GitHub.zip", "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write("portfolio_site/index.html", "index.html")
    for filename in pages_to_extract.values():
        zf.write(f"portfolio_site/assets/{filename}", f"assets/{filename}")

print("ZIP package created successfully.")