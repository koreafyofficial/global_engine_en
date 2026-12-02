"""Generate Days 5-7 (pin_19..pin_30) high-ticket Track B Pinterest pins and append to pin_queue.json."""
import json
from pathlib import Path
from build_pinterest_pins import (
    ASSETS,
    BASE_URL,
    OUT,
    build_checklist_pin,
    build_dual_pin,
    build_webtoon_pin,
)


def main():
    # --- DAY 5 QUEUE (4 High-Ticket Track B Pins) ---
    build_checklist_pin(
        "pin_19_ecoflow_vs_anker_jackery.png",
        "1kWh Power Station Showdown",
        "EcoFlow DELTA 2 vs Anker C1000 vs Jackery 1000 v2",
        "Which $499-$699 LiFePO4 battery wins for home backup?",
        ASSETS / "comics" / "comic_ecoflow_blackout.jpg",
        [
            "EcoFlow DELTA 2: 50-min 0-80% charge + expandable to 3kWh",
            "Anker SOLIX C1000: 1,056Wh + strong 5-year US warranty",
            "Jackery 1000 v2: Lightest 23.8 lbs + ultra-quiet charge",
            "All three deliver ~840Wh real 120V AC usable output",
            "Use 100W USB-C PD ports to skip 15-25W AC idle loss",
        ],
        "COMPARE ALL 3 + LIVE RUNTIME CALC  ->",
    )
    build_checklist_pin(
        "pin_20_best_4k_usbc_macbook.png",
        "MacBook Desk Upgrade",
        "Best 27\" 4K USB-C Monitors Under $450 for MacBook",
        "163 PPI Retina sharpness + single-cable 65W-96W PD",
        ASSETS / "comics" / "comic_4k_monitor.jpg",
        [
            "Dell S2725QC (~$349-$429): 4K 120Hz + 65W PD (Air pick)",
            "LG 27UP850K (~$349-$399): 96W PD + 400 nits + DCI-P3 95%",
            "Dell U2723QE (~$449): IPS Black + 90W PD + RJ45 Ethernet",
            "Avoid 27\" 1440p QHD (109 PPI) for macOS coding text",
            "One USB-C cable replaces charger + HDMI + USB hub",
        ],
        "SEE FULL 4K MONITOR BUYER GUIDE  ->",
    )
    build_checklist_pin(
        "pin_21_beelink_vs_geekom_minipc.png",
        "32GB Mini PC Showdown",
        "Beelink SER8 vs GEEKOM A8 Max vs Minisforum UM890",
        "Top $599-$749 complete 32GB/1TB Ryzen 7 Mini PCs",
        ASSETS / "comics" / "comic_m5_vs_minipc.jpg",
        [
            "Beelink SER8 (~$599): Quietest MSC2.0 vapor chamber",
            "GEEKOM A8 Max (~$749): 3-year US warranty + dual slots",
            "Minisforum UM890 (~$679): Dual USB4 + OCuLink eGPU",
            "All include pre-installed 32GB DDR5 + 1TB NVMe + Win 11",
            "Never buy $399 'Barebone' listings with 0GB RAM/SSD",
        ],
        "CHECK LIVE 32GB MINI PC DEALS  ->",
    )
    build_checklist_pin(
        "pin_22_quiet_ecoflow_fan_fix.png",
        "Power Station Pro Tip",
        "How to Fix 60dB Fan Noise & Idle Drain on DELTA 2",
        "4 simple settings that add hours to home backup",
        ASSETS / "comics" / "comic_ecoflow_blackout.jpg",
        [
            "Drop AC fast charge from 1,200W -> 300W in EcoFlow app",
            "Turn OFF the 120V AC switch when charging laptops/phones",
            "Use built-in 100W USB-C PD to avoid 18% inverter loss",
            "Keep LiFePO4 batteries above 32F (0C) before charging",
            "Test your exact router + monitor load in our free calc",
        ],
        "OPEN 120V AC RUNTIME CALCULATOR  ->",
    )

    # --- DAY 6 QUEUE (3 Track B + 1 Track A) ---
    build_checklist_pin(
        "pin_23_tb4_dock_vs_usbc_hub.png",
        "Thunderbolt 4 vs USB-C",
        "When You Actually Need a $249 Thunderbolt 4 Dock",
        "Don't overpay for 40Gbps if a $39 10Gbps hub fits",
        ASSETS / "comics" / "comic_webtoon_desk.jpg",
        [
            "Single 4K 60Hz monitor? $39 10Gbps USB-C hub is enough",
            "Dual 4K 60Hz + NVMe SSD? Buy 40Gbps Thunderbolt 4 once",
            "Skip $20 5Gbps hubs that lock HDMI to choppy 4K 30Hz",
            "Or buy a 4K USB-C PD monitor and skip the dock entirely",
            "Run our 10-second Wattage & Dock Selector tool free",
        ],
        "RUN FREE DOCK & WATTAGE SELECTOR  ->",
    )
    build_checklist_pin(
        "pin_24_macbook_13_vs_15_cost.png",
        "Apple Value Breakdown",
        "Is the 15-Inch MacBook Air Worth $200 More?",
        "Only 14 cents/day over 4 years — or wasted weight?",
        ASSETS / "comics" / "comic_m5_vs_minipc.jpg",
        [
            "Dock to a 27\" 4K monitor daily? Buy 13\" & save $200",
            "Code in cafes/couches laptop-only? 15\" gives +25% area",
            "Weight gap is just 0.62 lbs (2.71 lbs vs 3.33 lbs)",
            "15\" upgrades to 6-speaker audio with deeper desk bass",
            "Use our interactive 4-year daily cost calculator",
        ],
        "TRY 13\" VS 15\" DECISION PICKER  ->",
    )
    build_dual_pin(
        "pin_25_hardware_value_calc.png",
        "Free Interactive Tool",
        "Free Laptop, Mini PC & Monitor Value Calculator",
        "Score any two setups by USD price, RAM, SSD & lbs",
        ASSETS / "devto_cover_calculators.jpg",
        ASSETS / "charts" / "chart_m5_vs_minipc.png",
        "LAUNCH HARDWARE CALCULATOR FREE  ->",
    )
    build_webtoon_pin(
        "pin_26_pe_trap_4panel_webtoon.png",
        "Value Investing Comic (NFA)",
        "The Headline P/E Trap: Why Net Cash Changes Everything",
        "Cash-adjusted valuation explained in 4 quick panels",
        ASSETS / "webtoons" / "webtoon_4panel_pe_trap.png",
        "TRY FREE P/E FAIR VALUE SIMULATOR  ->",
    )

    # --- DAY 7 QUEUE (3 Track B + 1 Track A) ---
    build_checklist_pin(
        "pin_27_home_office_blackout_kit.png",
        "Remote Work Backup Kit",
        "8-Hour Home Office Blackout Kit: Exact Wattage Math",
        "Keep Wi-Fi, MacBook & 27\" monitor online all workday",
        ASSETS / "comics" / "comic_ecoflow_blackout.jpg",
        [
            "Wi-Fi Router + Modem on DC: ~20-25W (30+ hrs on 1kWh)",
            "MacBook Air + 27\" Monitor + Wi-Fi: ~110-120W (~7 hrs)",
            "Full Kitchen Fridge avg cycle: ~150W (~5.5 hrs usable)",
            "Skip space heaters (750W+) — they drain 1kWh in 1 hour",
            "Size your exact home desk load with our free calculator",
        ],
        "CALCULATE YOUR BLACKOUT RUNTIME  ->",
    )
    build_checklist_pin(
        "pin_28_macos_vs_windows_monitors.png",
        "Monitor Scaling Cheat Sheet",
        "27\" 4K vs 1440p QHD: Mac vs Windows Scaling Guide",
        "Why Windows loves 109 PPI while macOS needs 163 PPI",
        ASSETS / "comics" / "comic_4k_monitor.jpg",
        [
            "macOS removed subpixel smoothing -> 1440p text looks soft",
            "27\" 4K (163 PPI) restores razor-sharp Retina IDE fonts",
            "Windows ClearType looks crisp at 100% on 27\" QHD",
            "Gamers on Windows: 27\" QHD 165Hz (~$229) wins value",
            "MacBook coders: 27\" 4K USB-C PD (~$349) wins daily comfort",
        ],
        "COMPARE TOP 4K & QHD MONITORS  ->",
    )
    build_checklist_pin(
        "pin_29_quiet_coding_keyboard_picks.png",
        "Quiet Work Desk Gear",
        "Top 3 Quiet 75% Mechanical Keyboards for Zoom & Code",
        "Keychron K2 Pro vs NuPhy Air75 V2 vs Logitech MX Mini",
        ASSETS / "comics" / "comic_webtoon_desk.jpg",
        [
            "Keychron K2/K3 Pro (~$99): Hot-swap + Mac/Win switch",
            "NuPhy Air75 V2 (~$119): Low-profile flat wrist comfort",
            "Logitech MX Mini (~$149): Whisper-quiet 3-PC switch",
            "Avoid 50-60g clicky Blue switches on office/Zoom calls",
            "Add a $19 palm rest to eliminate afternoon wrist fatigue",
        ],
        "SEE QUIET CODING KEYBOARD PICKS  ->",
    )
    build_dual_pin(
        "pin_30_free_pe_valuation_sim.png",
        "Free US Stock Tool (NFA)",
        "Free P/E & Forward EPS Fair Value Simulator (USD)",
        "Model Bear, Base & Bull stock price targets in seconds",
        ASSETS / "devto_cover_calculators.jpg",
        ASSETS / "charts" / "chart_watchlist_margin_growth.png",
        "OPEN P/E SIMULATOR (NO LOGIN)  ->",
    )

    new_items = [
        # Day 5 (Dec 6)
        {
            "day": "Day 5",
            "status": "queued",
            "file": "pin_19_ecoflow_vs_anker_jackery.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "EcoFlow DELTA 2 vs Anker SOLIX C1000 vs Jackery 1000 v2 (1kWh Comparison)",
            "description": "Comparing the top three $499-$699 LiFePO4 1,024Wh portable power stations for home blackout backup and remote work UPS. Fast charge speed, weight in lbs, 5-year warranty, and real 120V AC runtime calculator. #BackupPower #EcoFlow #AnkerSOLIX #HomeOffice",
            "url": f"{BASE_URL}/posts/ecoflow-delta-2-honest-review-runtime.html",
        },
        {
            "day": "Day 5",
            "status": "queued",
            "file": "pin_20_best_4k_usbc_macbook.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "Best 27-Inch 4K USB-C Monitors Under $450 for MacBook Air & Pro (2026)",
            "description": "Compare Dell S2725QC (4K 120Hz, 65W PD), LG 27UP850K (96W PD, 400 nits), and Dell UltraSharp U2723QE (IPS Black + Ethernet). Crisp 163 PPI macOS Retina text over a single USB-C cable. #4KMonitor #MacBookSetup #DeskSetup #HomeOffice",
            "url": f"{BASE_URL}/posts/lg-27up850k-vs-dell-s2725qc-monitor.html",
        },
        {
            "day": "Day 5",
            "status": "queued",
            "file": "pin_21_beelink_vs_geekom_minipc.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "Beelink SER8 vs GEEKOM A8 Max vs Minisforum UM890: Best 32GB Mini PCs",
            "description": "Avoid $399 barebone listing traps! Compare three verified complete 32GB DDR5 / 1TB NVMe Ryzen 7 Mini PCs with quiet cooling, USB4, and Windows 11 Pro pre-installed. #MiniPC #PCSetup #HomeLab #TechValue",
            "url": f"{BASE_URL}/posts/minipc-buying-checklist-guide.html",
        },
        {
            "day": "Day 5",
            "status": "queued",
            "file": "pin_22_quiet_ecoflow_fan_fix.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "How to Silence 60dB Fan Noise & Stop Idle Drain on EcoFlow DELTA 2",
            "description": "Four simple EcoFlow DELTA 2 settings—dialing AC recharge down to 300W, switching off the 120V AC inverter idle drain, and using 100W USB-C PD—to get hours more outage runtime. #EcoFlow #PrepperTips #HomeBackup #PowerStation",
            "url": f"{BASE_URL}/posts/ecoflow-delta-2-honest-review-runtime.html",
        },
        # Day 6 (Dec 7)
        {
            "day": "Day 6",
            "status": "queued",
            "file": "pin_23_tb4_dock_vs_usbc_hub.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "Do You Really Need a $249 Thunderbolt 4 Dock? (5Gbps vs 10Gbps vs 40Gbps)",
            "description": "Stop wasting money on cheap $20 5Gbps hubs that drop 4K to 30Hz—or overpaying $249 for Thunderbolt 4 when a $39 10Gbps hub fits your desk. Includes free Wattage & Dock Selector. #DeskSetup #Thunderbolt4 #MacBookAccessories #HomeOffice",
            "url": f"{BASE_URL}/posts/thunderbolt-dock-gan-charger-guide.html",
        },
        {
            "day": "Day 6",
            "status": "queued",
            "file": "pin_24_macbook_13_vs_15_cost.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "MacBook Air M5 13-Inch vs 15-Inch: Is +25% Screen Area Worth $200?",
            "description": "Breaking down the $200 price gap (just 14 cents/day over 4 years), 2.71 vs 3.33 lbs weight, airline tray fit, and 6-speaker audio so you pick the right MacBook Air size first time. #MacBookAir #LaptopBuyingGuide #RemoteWork #AppleSetup",
            "url": f"{BASE_URL}/posts/m5-macbook-air-13-vs-15-guide.html",
        },
        {
            "day": "Day 6",
            "status": "queued",
            "file": "pin_25_hardware_value_calc.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "Free Laptop, Mini PC & Monitor Price-to-Performance Calculator (USD / lbs)",
            "description": "Plug in live Amazon US prices, CPU tier, RAM, SSD, and weight in lbs to compare any MacBook, Ryzen Mini PC, or 4K monitor objectively. 100% free browser tool with instant share links. #TechTools #MiniPC #MacBookAir #DeskSetup",
            "url": f"{BASE_URL}/widgets/it_value_calc_en.html",
        },
        {
            "day": "Day 6",
            "status": "queued",
            "file": "pin_26_pe_trap_4panel_webtoon.png",
            "board": "US Stocks & Valuation Models",
            "title": "The Headline P/E Ratio Trap Explained in 4 Panels (Net Cash Valuation)",
            "description": "Why comparing stocks by headline P/E alone misses massive net cash cushions like Airbnb's $10.1B balance sheet. Visual 4-panel investing comic + free P/E simulator (Not Financial Advice). #ValueInvesting #StockMarket #InvestingTips #Finance",
            "url": f"{BASE_URL}/posts/abnb-valuation-analysis.html",
        },
        # Day 7 (Dec 8)
        {
            "day": "Day 7",
            "status": "queued",
            "file": "pin_27_home_office_blackout_kit.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "8-Hour Home Office Blackout Kit: Exact Wattage Math for Wi-Fi & Laptop",
            "description": "How many Watt-hours do you actually need to keep a Wi-Fi router (25W), MacBook, and 27-inch monitor (120W) running through a full workday power outage? Calculate your exact runtime free. #HomeOffice #BlackoutPrep #BackupPower #RemoteWork",
            "url": f"{BASE_URL}/widgets/power_station_calc_en.html",
        },
        {
            "day": "Day 7",
            "status": "queued",
            "file": "pin_28_macos_vs_windows_monitors.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "27-Inch 4K vs 1440p QHD Monitor: Mac vs Windows Text Scaling Cheat Sheet",
            "description": "Why Windows ClearType looks sharp on 27-inch 1440p QHD (109 PPI) while macOS needs 27-inch 4K (163 PPI) for crisp Retina coding fonts. Compare top Amazon US picks under $450. #MonitorGuide #4KMonitor #DeskSetup #CodingSetup",
            "url": f"{BASE_URL}/posts/4k-vs-qhd-monitor-guide.html",
        },
        {
            "day": "Day 7",
            "status": "queued",
            "file": "pin_29_quiet_coding_keyboard_picks.png",
            "board": "Home Office & Tech Hardware Guides",
            "title": "Top 3 Quiet 75% Mechanical Keyboards for Coding & Zoom Calls ($99-$149)",
            "description": "Ditch loud clicky Blue switches! Compare Keychron K2/K3 Pro, NuPhy Air75 V2, and Logitech MX Mechanical Mini for all-day wrist comfort, quiet switches, and Mac/Windows multi-pairing. #MechanicalKeyboard #DeskSetup #CodingSetup #HomeOffice",
            "url": f"{BASE_URL}/posts/coding-keyboard-ergonomic-guide.html",
        },
        {
            "day": "Day 7",
            "status": "queued",
            "file": "pin_30_free_pe_valuation_sim.png",
            "board": "US Stocks & Valuation Models",
            "title": "Free US Stock P/E & Forward EPS Fair Value Simulator (Bear / Base / Bull)",
            "description": "Stress-test any US stock's Forward P/E multiple, implied PEG ratio, and Bear/Base/Bull price targets right in your browser with zero login. Educational tool only (Not Financial Advice). #StockAnalysis #ValueInvesting #USStocks #Investing",
            "url": f"{BASE_URL}/widgets/valuation_sim_en.html",
        },
    ]

    qpath = OUT / "pin_queue.json"
    existing = json.loads(qpath.read_text(encoding="utf-8"))
    # Keep Days 2-4, replace/append Days 5-7 idempotently
    base = [x for x in existing if x["day"] not in {"Day 5", "Day 6", "Day 7"}]
    merged = base + new_items
    qpath.write_text(json.dumps(merged, indent=2), encoding="utf-8")
    print(f"Updated {qpath.name}: {len(merged)} total queued pins (Days 2-7 = 6 days x 4 pins/day).")


if __name__ == "__main__":
    main()
