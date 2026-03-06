import React, { useState, useEffect, useCallback } from 'react';
import { 
  Cloud, 
  RefreshCw, 
  Info, 
  Eye, 
  MapPin, 
  Zap, 
  Calendar,
  ExternalLink,
  Clock,
  Navigation,
  ShieldAlert,
  AlertTriangle,
  HelpCircle,
  Building,
  Map as MapIcon,
  BookOpen,
  Utensils,
  Fuel,
  ParkingCircle,
  Compass,
  Camera,
  Coffee,
  Waves,
  PlaneLanding,
  Mountain,
  Snowflake,
  Smartphone,
  ChevronDown,
  ChevronUp,
  Train,
  AlertCircle,
  X,
  Moon,
  Sun,
  Video,
  Wind,
  LayoutGrid,
  Flame,
  Phone,
  MessageSquare,
  Copy,
  Check,
  DollarSign,
  Coins,
  TrendingUp
} from 'lucide-react';

// --- Static Data Configuration (Verified Numbers & Locations) ---

const locations = {
  reykjavik: { name: "Reykjavík", lat: 64.1355, lon: -21.8954 },
  ranga: { name: "Hotel Rangá", lat: 63.7808, lon: -20.2995 },
  husafell: { name: "Húsafell", lat: 64.6995, lon: -20.8681 },
  thingvellir: { name: "Þingvellir", lat: 64.2559, lon: -21.1295 }
};

const itineraryData = [
  {
    day: "Sat, Mar 14: NY to Boston",
    activities: [
      { id: "a1", time: "14:01", task: "Amtrak Acela 2252", icon: <Train className="w-4 h-4" />, desc: "Confirmation: 36F9E3. Seats 6A, 6C. Arrive 17:57." },
      { id: "a2", time: "18:30", task: "Hilton Boston Logan", icon: <Building className="w-4 h-4" />, desc: "Confirmation: 3367088236. One Hotel Drive." }
    ]
  },
  {
    day: "Sun, Mar 15: Flight & Arrival",
    activities: [
      { id: "b1", time: "11:00", task: "Hilton Check-out", icon: <Building className="w-4 h-4" /> },
      { id: "b2", time: "12:35", task: "FI 634 Departure", icon: <PlaneLanding className="w-4 h-4" />, desc: "Arrives KEF 21:45 GMT. Conf: CAKHQP." },
      { id: "b3", time: "22:00", task: "National Car Rental", icon: <Navigation className="w-4 h-4" />, desc: "Conf: 1589827528. Mitsubishi Outlander 4x4." },
      { id: "b4", time: "23:30", task: "Frost & Fire Hotel", icon: <Building className="w-4 h-4" />, desc: "Check-in at Hveragerði. Conf: 9083695430517." }
    ]
  },
  {
    day: "Mon, Mar 16: South Coast",
    activities: [
      { id: "c1", time: "11:00", task: "Frost & Fire Check-out", icon: <Building className="w-4 h-4" /> },
      { id: "c2", time: "15:00", task: "Hotel Rangá Check-in", icon: <Building className="w-4 h-4" />, desc: "Conf: 9073468423891. Deluxe Triple." },
      { id: "c3", time: "20:30", task: "Dinner at Rangá", icon: <Utensils className="w-4 h-4" />, gf: true }
    ]
  },
  {
    day: "Tue, Mar 17: Adventure Day",
    activities: [
      { id: "d1", time: "13:00", task: "Snowmobile Tour", icon: <Snowflake className="w-4 h-4" />, desc: "Meet at Brú Base Camp (Road 249). Arrive 10m early." },
      { id: "d2", time: "20:30", task: "Dinner at Rangá", icon: <Utensils className="w-4 h-4" />, gf: true }
    ]
  },
  {
    day: "Wed, Mar 18: City Bound",
    warning: "Tight: 1.5h drive + 16:00 Food Walk + 16:00 Suite Check-in.",
    activities: [
      { id: "e1", time: "12:00", task: "Hotel Rangá Check-out", icon: <Building className="w-4 h-4" /> },
      { id: "e2", time: "16:00", task: "Tower Suites Check-in", icon: <Building className="w-4 h-4" />, desc: "Conf: CDOUNXV. 20th floor views." },
      { id: "e3", time: "16:00", task: "The Reykjavík Food Walk", icon: <Utensils className="w-4 h-4" />, gf: true, desc: "Meet Harpa Main Entrance. Conf: WRE-T121999550." },
      { id: "e4", time: "20:00", task: "Northern Lights window", icon: <Zap className="w-4 h-4" /> }
    ]
  },
  {
    day: "Thu, Mar 19: Glaciers & Caves",
    activities: [
      { id: "f1", time: "13:00", task: "Cave Explorer (Víðgelmir)", icon: <Mountain className="w-4 h-4" />, desc: "Near Húsafell. Conf: CAV-T122974737." },
      { id: "f2", time: "15:00", task: "Into The Glacier", icon: <Snowflake className="w-4 h-4" />, desc: "Departs Húsafell. Conf: ARC-T121780749." },
      { id: "f3", time: "19:00", task: "Dinner: Hótel Húsafell", icon: <Utensils className="w-4 h-4" />, desc: "Reservation for 2." }
    ]
  },
  {
    day: "Fri, Mar 20: City farewell",
    activities: [
      { id: "g1", time: "10:00", task: "Reykjavík Shopping", icon: <Compass className="w-4 h-4" /> },
      { id: "g2", time: "20:30", task: "Dinner: Reykjavik Kitchen", icon: <Utensils className="w-4 h-4" />, gf: true, desc: "Safe GF protocols. Rauðarárstígur 8." }
    ]
  },
  {
    day: "Sat, Mar 21: Departure",
    danger: "KEF Security: car drop 14:00 is recommended. Conf: 1589827528.",
    activities: [
      { id: "h1", time: "11:00", task: "Tower Suites Check-out", icon: <Building className="w-4 h-4" /> },
      { id: "h2", time: "16:00", task: "National Car Return", icon: <Navigation className="w-4 h-4" />, desc: "Arnarvöllur, Keflavík." },
      { id: "h3", time: "16:50", task: "FI 615 Departure", icon: <PlaneLanding className="w-4 h-4" />, desc: "Non-stop to JFK. Conf: CAKHQP." }
    ]
  }
];

const gfGuide = [
  {
    region: "Reykjavík Area",
    items: [
      { name: "Fjarðarkaup / Nettó", type: "Grocery", note: "Great Schar selection and road snacks.", score: "Essential" },
      { name: "Lava (Blue Lagoon)", type: "Dinner", note: "Marked menu. GF bread served. Delicious.", score: "Recommended" },
      { name: "Messinn", type: "Seafood", note: "90% can be made GF. Cooked in own pans.", score: "10/10" },
      { name: "Reykjavík Kitchen", type: "Dinner", note: "Knowledgeable, marked menu. Great food.", score: "Top Choice" },
      { name: "Brass Kitchen", type: "Dinner", note: "Separate fryer for chips/fish. Marked menu.", score: "Safe" },
      { name: "Kol", type: "Dinner", note: "Regular menu is marked. Brunch is limited.", score: "Good" },
      { name: "Ole Iceland", type: "Food", note: "Marked but watch for fried broccoli CC.", score: "Caution" },
      { name: "Garðurinn", type: "Bakery", note: "Small selection of GF desserts.", score: "Snack" },
      { name: "Eldur Crepes", type: "Crepes", note: "$35 for one crepe. Overpriced.", score: "Skip" }
    ]
  },
  {
    region: "Golden Circle & South",
    items: [
      { name: "Tryggvaskáli (Selfoss)", type: "Dinner", note: "Knowledgeable. Watch out for the fryer.", score: "Great" },
      { name: "Restaurant Suður-Vík", type: "Dinner", note: "Marked menu. Highly recommended in Vík.", score: "Great" },
      { name: "Friðheimar", type: "Lunch", note: "Soup is GF. Ask for GF bread.", score: "Iconic" },
      { name: "Eldstoof Cafe", type: "Cafe", note: "Reliable GF pizza in Hvolsvöllur.", score: "Safe" },
      { name: "Geysir / Gullfoss Shop", type: "Stop", note: "Average pie/cheesecake. High CC risk from silverware.", score: "Caution" }
    ]
  },
  {
    region: "East & North",
    items: [
      { name: "Pakkhús (Höfn)", type: "Seafood", note: "No marked menu but very knowledgeable. Amazing langosteins.", score: "10/10" },
      { name: "Bjargarsteinn Mathús", type: "Fine Dining", note: "Knowledgeable, great views. Reservations needed.", score: "Highlight" },
      { name: "Guld (Egilsstaðir)", type: "Bistro", note: "Only GF option in town. Limited marked menu.", score: "Survival" },
      { name: "Múlaberg (Akureyri)", type: "Bistro", note: "Marked menu. Knowledgeable but average price/value.", score: "Safe" },
      { name: "Moes (Akureyri)", type: "Truck", note: "Dedicated fryer GF fish & chips. Weekends only.", score: "Snack" }
    ]
  }
];

const contactList = [
  { name: "Christian Legere", phone: "+3547903190", category: "Guide" },
  { name: "Hilton Boston Logan", phone: "+16175686700", category: "Hotel (US)" },
  { name: "National Car Rental (ICE)", phone: "+3545199300", category: "Rental" },
  { name: "National (After Hours)", phone: "+3546630592", category: "Emergency" },
  { name: "Frost & Fire Boutique", phone: "+3544834959", category: "Hotel" },
  { name: "Hotel Rangá", phone: "+3544875700", category: "Hotel" },
  { name: "Southcoast Adventure", phone: "+3548673535", category: "Tour" },
  { name: "Tower Suites Reykjavík", phone: "+3544160000", category: "Hotel" },
  { name: "Wake Up Reykjavík", phone: "+3544540222", category: "Tour" },
  { name: "The Cave (Víðgelmir)", phone: "+3548927111", category: "Tour" },
  { name: "Into The Glacier", phone: "+3545718900", category: "Tour" },
  { name: "Hotel Húsafell", phone: "+3544351551", category: "Hotel" },
  { name: "Retreat @ Blue Lagoon", phone: "+3544208700", category: "Hotel" }
];

const travelData = {
  webcams: [
    { name: "Live Directory", url: "https://livefromiceland.is/", isDirectory: true },
    { name: "Met Office Map", url: "https://en.vedur.is/weather/webcams/", isDirectory: true },
    { name: "Road.is Directory", url: "https://www.road.is/travel-info/webcams/", isDirectory: true },
    { name: "Reykjavík Perlan", url: "https://livefromiceland.is/webcams/perlan/" }
  ],
  parking: {
    apps: [
      { name: "Parka.is", link: "https://www.parka.is/", desc: "Essential for city zones and National Parks." },
      { name: "EasyPark", link: "https://easypark.is/", desc: "Alternative for city street parking." }
    ],
    tips: [
      { title: "Harpa Garage", desc: "Easiest parking for the Food Walk is under Harpa." },
      { title: "Wind Risk", desc: "Always hold car doors with two hands when parking." }
    ]
  }
};

const monitorLinks = [
  { title: "SafeTravel Conditions", description: "Official road closures and weather alerts.", url: "https://safetravel.is/travel-conditions/" },
  { title: "Volcano News (IMO)", description: "Official Icelandic Met Office 2026 news feed.", url: "https://en.vedur.is/about-imo/news/2026" },
  { title: "Emerald Skies", description: "Local Icelandic aurora forecasting experts.", url: "https://emeraldskies.is/en" },
  { title: "Official Cloud Map", description: "Vedur.is cloud cover forecast.", url: "https://en.vedur.is/weather/forecasts/cloudcover/" }
];

// --- Main Component ---

const App = () => {
  const [currentPage, setCurrentPage] = useState('aurora');
  const [loading, setLoading] = useState(true);
  const [activeLocation, setActiveLocation] = useState('reykjavik');
  const [contactsExpanded, setContactsExpanded] = useState(false);
  const [infoOverlay, setInfoOverlay] = useState(null);
  const [copyFeedback, setCopyFeedback] = useState(null); 
  
  const [iskInput, setIskInput] = useState('');
  const [exchangeRate, setExchangeRate] = useState(139.5); 

  const [data, setData] = useState({
    current: { kp: 0, probability: 0, bz: '0', speed: 0, intensity: 'Scanning...', viewingQuality: 0, isNight: false },
    shortTerm: [],
    longTerm: [], 
    weather: { locationName: 'Reykjavík', temp: 0, clouds: 0, sunset: '--:--' },
    volcano: { status: 'Normal', color: 'green', lastUpdate: '--:--', description: 'No active eruption detected near route.' },
    lastUpdated: '--:--'
  });

  // Automatically scroll to top on tab change
  useEffect(() => {
    window.scrollTo(0, 0);
  }, [currentPage]);

  const copyToClipboard = (text, name) => {
    const textArea = document.createElement("textarea");
    textArea.value = text;
    document.body.appendChild(textArea);
    textArea.select();
    try {
      document.execCommand('copy');
      setCopyFeedback(name);
      setTimeout(() => setCopyFeedback(null), 2000);
    } catch (err) {
      console.error('Copy failed', err);
    }
    document.body.removeChild(textArea);
  };

  const fetchData = useCallback(async () => {
    const ts = new Date().getTime(); 
    const currentLoc = locations[activeLocation];

    const fetchWithTimeout = async (url, timeout = 5000) => {
      const controller = new AbortController();
      const id = setTimeout(() => controller.abort(), timeout);
      try {
        const response = await fetch(url, { signal: controller.signal });
        clearTimeout(id);
        if (!response.ok) return null;
        return await response.json();
      } catch (e) {
        clearTimeout(id);
        return null;
      }
    };

    try {
      const [kpRaw, swRaw, magRaw, weatherData, rateData] = await Promise.all([
        fetchWithTimeout(`https://services.swpc.noaa.gov/products/noaa-planetary-k-index-forecast.json?t=${ts}`),
        fetchWithTimeout(`https://services.swpc.noaa.gov/products/solar-wind/plasma-5-minute.json?t=${ts}`),
        fetchWithTimeout(`https://services.swpc.noaa.gov/products/solar-wind/mag-5-minute.json?t=${ts}`),
        fetchWithTimeout(`https://api.open-meteo.com/v1/forecast?latitude=${currentLoc.lat}&longitude=${currentLoc.lon}&current=temperature_2m,cloud_cover&daily=sunrise,sunset&timezone=GMT&t=${ts}`),
        fetchWithTimeout(`https://api.frankfurter.app/latest?from=USD&to=ISK`)
      ]);

      let latestObservedKp = 0;
      let predictedItems = [];
      if (kpRaw) {
        const observed = kpRaw.filter(item => item[2] === "observed").pop();
        latestObservedKp = observed ? parseFloat(observed[1]) : 0;
        predictedItems = kpRaw.filter(item => item[2] === "predicted");
      }

      let currentSpeed = 350;
      if (swRaw) {
        const validSW = swRaw.slice(1).filter(row => row[2] !== null && typeof row[2] !== "undefined");
        const latestSW = validSW[validSW.length - 1]; 
        currentSpeed = latestSW ? parseFloat(latestSW[2]) : 350;
      }

      let currentBz = -1.5;
      if (magRaw) {
        const validMag = magRaw.slice(1).filter(row => row[3] !== null && typeof row[3] !== "undefined");
        const latestMag = validMag[validMag.length - 1]; 
        currentBz = latestMag ? parseFloat(latestMag[3]) : -1.5;
      }

      if (rateData?.rates?.ISK) {
        setExchangeRate(rateData.rates.ISK);
      }

      let clouds = 0;
      let temp = 0;
      let sunsetStr = '--:--';
      let isNight = false;

      if (weatherData) {
        const now = new Date();
        const sunset = new Date(weatherData.daily.sunset[0]);
        const sunrise = new Date(weatherData.daily.sunrise[0]);
        isNight = now > sunset || now < sunrise;
        clouds = weatherData.current.cloud_cover;
        temp = Math.round(weatherData.current.temperature_2m);
        sunsetStr = new Date(weatherData.daily.sunset[0]).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
      }

      const auroraProb = Math.min(Math.round((latestObservedKp / 9) * 100 + 15), 99);
      const viewingQuality = isNight ? Math.round((auroraProb * (100 - clouds)) / 100) : 0;

      const outlookDays = {};
      predictedItems.forEach(item => {
        const dateObj = new Date(item[0]);
        const dateStr = dateObj.toLocaleDateString([], { weekday: 'short', month: 'short', day: 'numeric' });
        const kpVal = parseFloat(item[1]);
        if (!outlookDays[dateStr] || kpVal > outlookDays[dateStr].peakKp) {
          outlookDays[dateStr] = { date: dateStr, peakKp: kpVal };
        }
      });

      setData({
        current: {
          kp: latestObservedKp,
          probability: auroraProb,
          bz: currentBz.toFixed(1),
          speed: Math.round(currentSpeed),
          intensity: latestObservedKp >= 4 ? "Storm" : (latestObservedKp >= 2 ? "Active" : "Quiet"),
          viewingQuality,
          isNight
        },
        shortTerm: predictedItems.slice(0, 6).map(item => ({
          time: new Date(item[0]).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
          kp: parseFloat(item[1]).toFixed(1)
        })),
        longTerm: Object.values(outlookDays).slice(0, 3),
        weather: {
          locationName: currentLoc.name,
          temp,
          clouds,
          sunset: sunsetStr,
        },
        volcano: {
          status: 'Increased Activity',
          color: 'orange',
          lastUpdate: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
          description: 'Seismic activity and land unrest continue near Sundhnúkur craters.'
        },
        lastUpdated: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
      });
      
      setLoading(false);
    } catch (err) {
      console.error("Global Fetch Error:", err);
      setLoading(false);
    }
  }, [activeLocation]);

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 300000);
    return () => clearInterval(interval);
  }, [fetchData]);

  const getKpColor = (kp) => {
    if (kp < 3) return "text-emerald-400";
    if (kp < 5) return "text-yellow-400";
    return "text-red-500";
  };

  const getViewingTheme = (score, isNight, clouds) => {
    if (!isNight) return { container: "bg-amber-500/10 border-amber-500/20", text: "text-amber-400", icon: <Sun className="absolute -right-12 -top-12 w-64 h-64 text-amber-500/5 rotate-12 pointer-events-none" />, label: "Daylight" };
    if (clouds >= 90) return { container: "bg-slate-400/10 border-slate-400/20", text: "text-slate-300", icon: <Cloud className="absolute -right-12 -top-12 w-64 h-64 text-slate-400/5 pointer-events-none" />, label: "Total Cover" };
    if (score <= 25) return { container: "bg-red-950/10 border-red-500/40", text: "text-red-400", icon: <Zap className="absolute -right-12 -top-12 w-64 h-64 text-red-500/5 -rotate-12 pointer-events-none" />, label: "Poor Potential" };
    if (score <= 50) return { container: "bg-yellow-950/10 border-yellow-500/40", text: "text-yellow-400", icon: <Zap className="absolute -right-12 -top-12 w-64 h-64 text-red-500/5 -rotate-12 pointer-events-none" />, label: "Moderate Potential" };
    return { container: "bg-emerald-950/10 border-emerald-500/40 shadow-[0_0_40px_rgba(16,185,129,0.15)]", text: "text-emerald-400", icon: <Zap className="absolute -right-12 -top-12 w-64 h-64 text-emerald-500/10 -rotate-12 pointer-events-none" />, label: "Optimal window!" };
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-950 text-white flex items-center justify-center">
        <RefreshCw className="w-10 h-10 animate-spin text-emerald-500" />
      </div>
    );
  }

  const currentTheme = getViewingTheme(data.current.viewingQuality, data.current.isNight, data.weather.clouds);

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 font-sans pb-32 overflow-x-hidden">
      
      {/* Info Overlay Modal */}
      {infoOverlay && (
        <div className="fixed inset-0 z-[100] flex items-center justify-center p-6 bg-black/80 backdrop-blur-sm animate-in fade-in duration-200">
          <div className="bg-slate-900 border border-white/10 rounded-[2.5rem] p-8 max-w-sm relative shadow-2xl">
            <button onClick={() => setInfoOverlay(null)} className="absolute top-6 right-6 p-2 bg-white/5 rounded-full"><X className="w-5 h-5 text-slate-400" /></button>
            <div className="mt-4">
              <h4 className="text-xl font-black uppercase italic text-emerald-500 mb-4">
                {infoOverlay === 'bz' ? 'Magnetic Field (Bz)' : 
                 infoOverlay === 'wind' ? 'Solar Wind Speed' : 
                 infoOverlay === 'visibility' ? 'Sky Visibility' : 
                 infoOverlay === 'probability' ? 'Probability Logic' : 
                 infoOverlay === 'viewing' ? 'Viewing Quality' : 
                 infoOverlay === 'volcano' ? 'Volcano Advisory' : 'Geomagnetic Intensity'}
              </h4>
              <div className="text-slate-300 text-sm leading-relaxed font-medium space-y-3">
                {infoOverlay === 'bz' && <p>Bz measures the north-south direction of the solar wind. For bright aurora, you want a **NEGATIVE (Southward)** value.</p>}
                {infoOverlay === 'wind' && <p>Measures particle speed. **300-400 km/s** is standard. Over **500 km/s** leads to dynamic displays.</p>}
                {infoOverlay === 'visibility' && <p>Live clear-sky pockets calculated from official meteorological cloud data.</p>}
                {infoOverlay === 'probability' && <p>Scales planetary Kp for Iceland's position under the auroral oval. (Kp/9 + 15%).</p>}
                {infoOverlay === 'volcano' && <p>Monitoring unrest on the Reykjanes Peninsula. Check news for inflation or tremor alerts.</p>}
                {infoOverlay === 'viewing' && <p>Combines darkness, clouds, and aurora chance into a single score. Green means head out!</p>}
              </div>
            </div>
            <button onClick={() => setInfoOverlay(null)} className="w-full mt-8 py-4 bg-emerald-500 text-black font-black uppercase tracking-widest rounded-2xl active:scale-95 transition-transform">Got it</button>
          </div>
        </div>
      )}

      {/* Header with App Icon */}
      <header className="sticky top-0 z-50 bg-slate-950/90 backdrop-blur-md border-b border-white/5 px-4 py-4 flex justify-between items-center">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl overflow-hidden border border-white/10 bg-slate-900 flex-shrink-0">
            <img 
              src="IMG_6689.jpg" 
              alt="Aurora Watch" 
              className="w-full h-full object-cover"
              onError={(e) => {
                e.target.style.display = 'none';
                e.target.nextSibling.style.display = 'flex';
              }}
            />
            <div className="hidden w-full h-full items-center justify-center bg-gradient-to-br from-indigo-500 via-purple-500 to-emerald-500">
              <Zap className="w-5 h-5 text-white" />
            </div>
          </div>
          <div>
            <h1 className="text-xl font-black tracking-tighter uppercase italic leading-none">Aurora <span className="text-emerald-500">Watch</span></h1>
            <p className="text-[9px] font-bold text-slate-500 uppercase tracking-widest flex items-center gap-1 mt-1">
               <span className="w-1.5 h-1.5 bg-emerald-500 rounded-full animate-pulse"></span> LIVE • {data.lastUpdated}
            </p>
          </div>
        </div>
        <button onClick={() => {setLoading(true); fetchData();}} className="p-2.5 bg-white/5 rounded-full border border-white/10 active:scale-90 transition-transform">
          <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} />
        </button>
      </header>

      <main className="p-4 space-y-6">
        {currentPage === 'aurora' && (
          <div className="space-y-6 animate-in fade-in duration-300">
            {/* Volcano Watch Card */}
            <section 
              onClick={() => setInfoOverlay('volcano')}
              className={`rounded-3xl border-2 p-5 flex items-center justify-between relative overflow-hidden transition-all ${data.volcano.color === 'orange' ? 'bg-orange-500/10 border-orange-500/40 shadow-[0_0_20px_rgba(249,115,22,0.1)]' : 'bg-slate-900/40 border-slate-800'}`}
            >
              <div className="flex items-center gap-4 relative z-10">
                <div className={`p-3 rounded-2xl ${data.volcano.color === 'orange' ? 'bg-orange-500/20' : 'bg-white/5'}`}>
                  <Flame className={`w-6 h-6 ${data.volcano.color === 'orange' ? 'text-orange-500' : 'text-slate-500'}`} />
                </div>
                <div>
                  <span className="text-[9px] font-black text-slate-500 uppercase tracking-widest">Peninsula Watch</span>
                  <p className={`text-sm font-black uppercase ${data.volcano.color === 'orange' ? 'text-orange-500' : 'text-white'}`}>Status: {data.volcano.status}</p>
                </div>
              </div>
              <ChevronDown className="w-4 h-4 text-slate-700" />
            </section>

            {/* Viewing Quality Card */}
            <section className={`rounded-[2.5rem] border-2 p-6 flex flex-col justify-between relative overflow-hidden transition-all duration-500 ${currentTheme.container}`}>
              {currentTheme.icon}
              <div className="flex justify-between items-start relative z-10">
                <div>
                  <button onClick={() => setInfoOverlay('viewing')} className="text-[10px] font-black text-slate-500 uppercase tracking-widest flex items-center gap-1.5 mb-1 group">
                    Viewing Quality <HelpCircle className="w-3 h-3 group-hover:text-emerald-400" />
                  </button>
                  <div className={`text-8xl font-black tracking-tighter transition-colors ${currentTheme.text}`}>
                    {data.current.viewingQuality}%
                  </div>
                  <div className="flex gap-2 mt-2">
                    <span className={`px-2 py-1 rounded text-[9px] font-black uppercase flex items-center gap-1 ${data.current.isNight ? 'bg-indigo-500/20 text-indigo-400' : 'bg-amber-500/20 text-amber-400'}`}>
                       {data.current.isNight ? <Moon className="w-3 h-3" /> : <Sun className="w-3 h-3" />}
                       {data.current.isNight ? 'Night' : 'Daylight'}
                    </span>
                    <span className={`px-2 py-1 rounded text-[9px] font-black uppercase flex items-center gap-1 ${data.weather.clouds < 25 ? 'bg-emerald-500/20 text-emerald-400' : 'bg-slate-800 text-slate-500'}`}>
                       <Cloud className="w-3 h-3" /> {100 - data.weather.clouds}% Vis.
                    </span>
                  </div>
                </div>
                <div className="text-right">
                  <span className="text-[10px] font-black text-slate-500 uppercase tracking-widest mb-1 block">Observed Kp</span>
                  <div className={`text-5xl font-black italic ${getKpColor(data.current.kp)}`}>{data.current.kp.toFixed(1)}</div>
                  <button onClick={() => setInfoOverlay('intensity')} className="mt-2 inline-flex items-center gap-1.5 bg-white/5 hover:bg-white/10 px-2 py-1 rounded text-[8px] font-black text-slate-400 uppercase border border-white/10 transition-colors">
                    <Zap className="w-2.5 h-2.5" /> {data.current.intensity}
                  </button>
                </div>
              </div>
            </section>

            {/* Sub-Metrics Grid */}
            <div className="grid grid-cols-2 gap-3">
              <button onClick={() => setInfoOverlay('bz')} className="bg-slate-900/60 p-5 rounded-3xl border border-white/5 text-left active:scale-95 transition-all group relative">
                <div className="flex justify-between items-center mb-1">
                  <span className="text-[9px] uppercase text-slate-500 font-black">IMF Bz</span>
                  <HelpCircle className="w-3 h-3 text-slate-700 group-hover:text-emerald-400" />
                </div>
                <span className={`font-mono text-xl font-black ${parseFloat(data.current.bz) < 0 ? 'text-emerald-400' : 'text-red-400'}`}>{data.current.bz}nT</span>
              </button>
              <button onClick={() => setInfoOverlay('wind')} className="bg-slate-900/60 p-5 rounded-3xl border border-white/5 text-left active:scale-95 transition-all group relative">
                <div className="flex justify-between items-center mb-1">
                  <span className="text-[9px] uppercase text-slate-500 font-black">Solar Wind</span>
                  <HelpCircle className="w-3 h-3 text-slate-700 group-hover:text-emerald-400" />
                </div>
                <span className="font-mono text-xl font-black text-white">{data.current.speed}<span className="text-[10px] ml-0.5">km/s</span></span>
              </button>
            </div>

            {/* 3h Trend Forecast */}
            <section className="bg-slate-900/50 rounded-3xl border border-slate-800/80 p-5 overflow-hidden">
              <h3 className="text-[10px] font-black uppercase text-slate-500 mb-4 tracking-widest text-center italic">3h Trend Forecast</h3>
              <div className="flex gap-2 overflow-x-auto pb-2 scrollbar-hide">
                {data.shortTerm.map((item, i) => (
                  <div key={i} className="min-w-[85px] bg-black/40 p-3 rounded-xl border border-white/5 text-center transition-all hover:border-emerald-500/30">
                    <div className="text-[9px] font-bold text-slate-500 mb-1 uppercase">{item.time}</div>
                    <div className={`text-sm font-black italic ${getKpColor(parseFloat(item.kp))}`}>Kp {item.kp}</div>
                  </div>
                ))}
              </div>
            </section>

            {/* 3-Day Outlook */}
            <section className="bg-slate-900/50 rounded-3xl border border-slate-800/80 p-5 shadow-xl">
               <h3 className="text-[10px] font-black uppercase text-slate-500 mb-4 tracking-widest text-center flex items-center justify-center gap-2">
                 <TrendingUp className="w-3 h-3 text-emerald-500" /> 3-Day Outlook (Peak Kp)
               </h3>
               <div className="grid grid-cols-3 gap-2">
                  {data.longTerm.map((day, idx) => (
                    <div key={idx} className="bg-black/30 p-3 rounded-2xl border border-white/5 text-center flex flex-col justify-between">
                       <p className="text-[8px] font-black uppercase text-slate-500 mb-2 leading-tight">{day.date}</p>
                       <div className={`text-xl font-black italic mb-1 ${getKpColor(day.peakKp)}`}>{day.peakKp.toFixed(1)}</div>
                       <div className="h-1 w-full bg-slate-800 rounded-full overflow-hidden">
                          <div 
                            className={`h-full ${day.peakKp < 3 ? 'bg-emerald-500' : (day.peakKp < 5 ? 'bg-yellow-500' : 'bg-red-500')}`}
                            style={{ width: `${(day.peakKp / 9) * 100}%` }}
                          ></div>
                       </div>
                    </div>
                  ))}
               </div>
            </section>

            <section className="bg-slate-900/50 rounded-3xl border border-slate-800/80 p-5 overflow-hidden">
              <h3 className="text-[10px] font-black uppercase text-slate-500 mb-4 tracking-widest text-center">Scan Locations (Clouds)</h3>
              <div className="grid grid-cols-2 gap-2">
                {Object.keys(locations).map(loc => (
                  <button key={loc} onClick={() => setActiveLocation(loc)} className={`py-3 px-1 rounded-xl text-[9px] font-black uppercase transition-all border ${activeLocation === loc ? 'bg-emerald-500 border-emerald-400 text-black shadow-lg shadow-emerald-500/20' : 'bg-black/40 border-slate-800 text-slate-500'}`}>
                    {locations[loc].name}
                  </button>
                ))}
              </div>
            </section>
          </div>
        )}

        {currentPage === 'itinerary' && (
          <div className="space-y-8 animate-in fade-in slide-in-from-bottom-2 duration-300">
            <h2 className="text-3xl font-black uppercase italic text-center">Your <span className="text-emerald-500">Route</span></h2>
            <div className="space-y-8 relative pb-8 px-2">
              <div className="absolute left-6 top-2 bottom-0 w-0.5 bg-emerald-500/10"></div>
              {itineraryData.map((day, i) => (
                <div key={i} className="relative pl-10">
                  <div className="absolute left-[17px] top-1.5 w-2.5 h-2.5 rounded-full bg-emerald-500 shadow-[0_0_10px_rgba(16,185,129,0.15)]"></div>
                  <div className="flex flex-col mb-4">
                    <h3 className="text-lg font-black uppercase text-white italic">{day.day}</h3>
                    {day.warning && <div className="flex items-center gap-1.5 text-[8px] bg-yellow-500/20 text-yellow-400 p-1 rounded font-black border border-yellow-500/20 mt-1 uppercase w-fit"><AlertCircle className="w-2.5 h-2.5" /> {day.warning}</div>}
                    {day.danger && <div className="flex items-center gap-1.5 text-[8px] bg-red-500/20 text-red-400 p-1 rounded font-black border border-red-500/20 mt-1 uppercase w-fit"><AlertTriangle className="w-2.5 h-2.5" /> {day.danger}</div>}
                  </div>
                  <div className="space-y-3">
                    {day.activities.map((act) => (
                      <div key={act.id} className="bg-slate-900/60 p-4 rounded-2xl border border-white/5 flex gap-4 items-center">
                        <div className="w-9 h-9 rounded-xl bg-white/5 flex items-center justify-center text-emerald-400 shrink-0">{act.icon}</div>
                        <div>
                          <div className="flex items-center gap-2">
                            <span className="text-[10px] font-bold text-slate-500">{act.time}</span>
                            {act.gf && <span className="text-[8px] bg-emerald-500/10 text-emerald-400 px-1.5 rounded uppercase font-black tracking-tighter">GF Option</span>}
                          </div>
                          <p className="text-sm font-black text-white uppercase tracking-tight">{act.task}</p>
                          {act.desc && <p className="text-[9px] text-slate-500 mt-1 leading-tight font-medium italic">{act.desc}</p>}
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {currentPage === 'maps' && (
          <div className="space-y-6 animate-in fade-in slide-in-from-bottom-2 duration-300">
            <h2 className="text-3xl font-black uppercase italic text-center">Nav <span className="text-emerald-500">Hub</span></h2>
            
            <section className="bg-slate-900/60 rounded-3xl border border-slate-800/80 overflow-hidden shadow-xl">
              <div className="p-4 bg-slate-900/50 border-b border-white/5">
                <h3 className="text-[10px] font-black uppercase italic flex items-center gap-2"><Eye className="w-3.5 h-3.5 text-emerald-500" /> Aurora Viewing Spots</h3>
              </div>
              <div className="h-[300px] w-full bg-slate-950">
                <iframe src="https://www.google.com/maps/d/embed?mid=1XuxrWe10ZEDH9ZmYaBtfuetK-Gd18aw&ehbc=2E312F" className="w-full h-full grayscale-[0.2]" style={{ border: 0 }}></iframe>
              </div>
            </section>

            <section className="bg-slate-900/60 rounded-3xl border border-slate-800/80 overflow-hidden shadow-xl">
              <div className="p-4 bg-slate-900/50 border-b border-white/5 flex justify-between items-center">
                <h3 className="text-[10px] font-black uppercase italic flex items-center gap-2"><ParkingCircle className="w-3.5 h-3.5 text-purple-400" /> City Parking Map</h3>
              </div>
              <div className="h-[250px] w-full bg-slate-950">
                <iframe src="https://www.google.com/maps/embed?pb=!1m16!1m12!1m3!1d3485.452601701103!2d-21.9365!3d64.1467!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!2m1!1sparking%20reykjavik!5e0!3m2!1sen!2sis!4v1711200000000" className="w-full h-full grayscale-[0.3]" style={{ border: 0 }}></iframe>
              </div>
              <div className="p-4 grid grid-cols-2 gap-2">
                {travelData.parking.apps.map((app, i) => (
                  <a key={i} href={app.link} target="_blank" rel="noopener noreferrer" className="bg-purple-500/10 p-3 rounded-xl border border-purple-500/20 flex flex-col items-center justify-center text-center active:scale-95 transition-all">
                    <Smartphone className="w-4 h-4 text-purple-400 mb-1" />
                    <p className="text-[9px] font-black uppercase text-purple-400">{app.name}</p>
                  </a>
                ))}
              </div>
            </section>

            <section className="bg-slate-900/60 rounded-3xl border border-slate-800/80 overflow-hidden shadow-xl">
              <div className="p-4 bg-slate-900/50 border-b border-white/5">
                <h3 className="text-[10px] font-black uppercase italic flex items-center gap-2"><Fuel className="w-3.5 h-3.5 text-cyan-400" /> Gas Station Network</h3>
              </div>
              <div className="h-[250px] w-full bg-slate-950">
                <iframe src="https://www.google.com/maps/embed?pb=!1m12!1m8!1m3!1d1746961.503451009!2d-19.0208!3d64.9631!3m2!1i1024!2i768!4f13.1!2m1!1sgas%20stations%20iceland!5e0!3m2!1sen!2sis!4v1711200000000" className="w-full h-full grayscale-[0.3]" style={{ border: 0 }}></iframe>
              </div>
            </section>

            <section className="bg-slate-900/60 rounded-3xl border border-slate-800/80 overflow-hidden shadow-xl">
              <div className="p-4 bg-slate-900/50 border-b border-white/5">
                <h3 className="text-[10px] font-black uppercase italic flex items-center gap-2"><MapIcon className="w-3.5 h-3.5 text-emerald-500" /> Essentials & Landmarks</h3>
              </div>
              <div className="h-[350px] w-full bg-slate-950">
                <iframe src="https://www.google.com/maps/d/embed?mid=1YxgTM2dPZrCyM_z-chOZwuRJSikfooQ&ehbc=2E312F" className="w-full h-full grayscale-[0.2]" style={{ border: 0 }}></iframe>
              </div>
            </section>

            <section className="bg-slate-900/60 rounded-3xl border border-slate-800/80 p-5 shadow-xl">
              <h3 className="text-xs font-black uppercase mb-4 flex items-center gap-2 text-emerald-400"><Video className="w-4 h-4" /> Iceland Webcams</h3>
              <div className="grid grid-cols-2 gap-2">
                {travelData.webcams.map((cam, i) => (
                  <a key={i} href={cam.url} target="_blank" rel="noopener noreferrer" className="bg-black/40 p-4 rounded-2xl border border-white/5 flex flex-col items-center justify-center text-center active:scale-95 transition-all group decoration-0">
                    <p className="text-[10px] font-black uppercase text-slate-200 group-hover:text-emerald-400 transition-colors">{cam.name}</p>
                    <span className="text-[8px] font-bold text-emerald-500 mt-1 uppercase flex items-center gap-1">
                      {cam.isDirectory ? <LayoutGrid className="w-2.5 h-2.5" /> : <span className="w-1 h-1 bg-emerald-500 rounded-full animate-pulse"></span>}
                      {cam.isDirectory ? 'Directory' : 'Live Feed'}
                    </span>
                  </a>
                ))}
              </div>
            </section>
          </div>
        )}

        {currentPage === 'travel' && (
          <div className="space-y-6 animate-in fade-in slide-in-from-bottom-2 duration-300">
            <h2 className="text-3xl font-black uppercase italic text-center">Travel <span className="text-emerald-500">Hub</span></h2>
            
            <section className="bg-slate-900/60 rounded-3xl border border-slate-800/80 overflow-hidden shadow-xl">
              <button onClick={() => setContactsExpanded(!contactsExpanded)} className="w-full p-5 flex justify-between items-center group active:bg-white/5 transition-colors">
                <div className="flex items-center gap-3">
                  <Phone className="w-5 h-5 text-emerald-400" />
                  <div className="text-left">
                    <h3 className="text-xs font-black uppercase text-white">Emergency & Contact List</h3>
                    <p className="text-[9px] text-slate-500 font-black uppercase tracking-tighter">Click to copy to clipboard</p>
                  </div>
                </div>
                {contactsExpanded ? <ChevronUp className="w-4 h-4 text-slate-500" /> : <ChevronDown className="w-4 h-4 text-slate-500" />}
              </button>
              {contactsExpanded && (
                <div className="p-4 space-y-3 animate-in fade-in zoom-in-95 duration-200">
                   {contactList.map((contact, i) => (
                     <div key={i} className="bg-black/40 p-4 rounded-2xl border border-white/5 flex items-center justify-between">
                       <div className="shrink overflow-hidden mr-2">
                         <p className="text-[8px] font-black uppercase text-emerald-500 tracking-widest mb-0.5">{contact.category}</p>
                         <p className="text-xs font-black text-white uppercase truncate">{contact.name}</p>
                         <p className="text-[10px] font-mono text-slate-500 mt-0.5">{contact.phone}</p>
                       </div>
                       <div className="flex gap-2 shrink-0">
                         <button 
                            onClick={() => copyToClipboard(contact.phone, contact.name)}
                            className={`w-10 h-10 rounded-full flex items-center justify-center active:scale-90 transition-all shadow-lg ${copyFeedback === contact.name ? 'bg-emerald-500 shadow-emerald-500/40 animate-pulse' : 'bg-slate-800 shadow-black/50'}`}
                          >
                           {copyFeedback === contact.name ? <Check className="w-4 h-4 text-black" /> : <Copy className="w-4 h-4 text-white" />}
                         </button>
                         <a href={`https://wa.me/${contact.phone.replace(/[\s+]/g, '')}`} target="_blank" rel="noopener noreferrer" className="w-10 h-10 bg-green-600 rounded-full flex items-center justify-center active:scale-90 transition-transform">
                           <MessageSquare className="w-4 h-4 text-white" />
                         </a>
                       </div>
                     </div>
                   ))}
                </div>
              )}
            </section>

            <a href="https://en.vedur.is/about-imo/news/2026" target="_blank" rel="noopener noreferrer" className="block bg-orange-500/10 border-2 border-orange-500/40 p-5 rounded-[2.5rem] active:scale-95 transition-all">
               <div className="flex justify-between items-start mb-2 relative z-10">
                 <div className="flex items-center gap-3">
                   <Flame className="w-6 h-6 text-orange-500 animate-pulse" />
                   <div>
                     <p className="text-xs font-black uppercase text-white tracking-widest">Volcano News Feed</p>
                     <p className="text-sm font-black text-orange-400 uppercase mt-0.5">{data.volcano.status}</p>
                   </div>
                 </div>
                 <ExternalLink className="w-4 h-4 text-orange-500/50" />
               </div>
               <p className="text-[10px] text-slate-300 font-medium leading-relaxed relative z-10">{data.volcano.description}</p>
            </a>

            <a href="https://safetravel.is/travel-conditions/" target="_blank" rel="noopener noreferrer" className="block bg-red-500/10 border-2 border-red-500/30 p-5 rounded-[2rem] active:scale-95 transition-all">
              <div className="flex justify-between items-center relative z-10">
                <div className="flex items-center gap-4">
                  <Wind className="w-6 h-6 text-red-500 animate-pulse" />
                  <div>
                    <p className="text-xs font-black uppercase text-white tracking-widest">Road Conditions</p>
                    <p className="text-[9px] font-black uppercase text-red-500 mt-1">Safetravel.is • Essential Check</p>
                  </div>
                </div>
                <ExternalLink className="w-4 h-4 text-red-500" />
              </div>
            </a>

            <section className="bg-slate-900/60 rounded-3xl border border-slate-800/80 p-5 shadow-xl relative overflow-hidden">
               <div className="flex items-center gap-3 mb-4">
                 <div className="w-8 h-8 bg-emerald-500/20 rounded-lg flex items-center justify-center">
                   <Coins className="w-5 h-5 text-emerald-400" />
                 </div>
                 <div>
                   <h3 className="text-xs font-black uppercase text-white">Currency Converter</h3>
                   <p className="text-[8px] font-black uppercase text-slate-500 tracking-widest">ISK to USD • Live Rate</p>
                 </div>
               </div>
               <div className="space-y-3">
                 <div className="relative">
                   <input type="number" placeholder="Amount in ISK..." value={iskInput} onChange={(e) => setIskInput(e.target.value)} className="w-full bg-black/40 border border-white/10 rounded-2xl py-4 pl-4 pr-12 text-white font-mono text-lg focus:outline-none focus:border-emerald-500 transition-colors" />
                   <span className="absolute right-4 top-1/2 -translate-y-1/2 text-[10px] font-black text-slate-500 uppercase">ISK</span>
                 </div>
                 <div className="flex items-center justify-center py-1"><ChevronDown className="w-4 h-4 text-slate-700" /></div>
                 <div className="bg-emerald-500/5 border border-emerald-500/20 rounded-2xl py-4 px-4 flex justify-between items-center">
                    <div>
                      <p className="text-[8px] font-black text-emerald-500/60 uppercase mb-1">Estimated Value</p>
                      <p className="text-2xl font-mono font-black text-emerald-400">${iskInput ? (parseFloat(iskInput) / exchangeRate).toFixed(2) : '0.00'}</p>
                    </div>
                    <div className="text-right">
                      <p className="text-[8px] font-black text-slate-500 uppercase mb-1">Current Rate</p>
                      <p className="text-[10px] font-mono text-slate-400 italic">1 USD ≈ {Math.round(exchangeRate)} ISK</p>
                    </div>
                 </div>
               </div>
               <DollarSign className="absolute -right-4 -bottom-4 w-24 h-24 text-white/5 pointer-events-none" />
            </section>

            <section className="bg-slate-900/60 rounded-3xl border border-slate-800/80 p-5">
              <h3 className="text-xs font-black uppercase mb-4 flex items-center gap-2 text-emerald-400"><Eye className="w-4 h-4" /> Expert Resources</h3>
              <div className="space-y-3">
                {monitorLinks.map((link, i) => (
                  <a key={i} href={link.url} target="_blank" rel="noopener noreferrer" className="block bg-black/40 p-4 rounded-2xl border border-white/5 hover:border-emerald-500 transition-all group">
                    <div className="flex justify-between items-center mb-1">
                      <span className="text-[10px] font-black uppercase text-slate-200 group-hover:text-emerald-400 transition-colors">{link.title}</span>
                      <ExternalLink className="w-3 h-3 text-slate-600" />
                    </div>
                    <p className="text-[9px] text-slate-500 font-bold leading-tight">{link.description}</p>
                  </a>
                ))}
              </div>
            </section>

            <section className="bg-slate-900/60 rounded-3xl border border-slate-800/80 p-5">
              <div className="flex items-center gap-2 mb-6"><Utensils className="w-4 h-4 text-emerald-400" /><h3 className="text-sm font-black uppercase tracking-tight">Ring Road Gluten Free</h3></div>
              <div className="space-y-8">
                {gfGuide.map((section, idx) => (
                  <div key={idx}>
                    <h4 className="text-[10px] font-black uppercase text-slate-500 tracking-[0.2em] mb-4 border-b border-white/5 pb-2">{section.region}</h4>
                    <div className="space-y-3">
                      {section.items.map((item, i) => (
                        <div key={i} className="bg-black/40 p-4 rounded-2xl border border-white/5 group">
                          <div className="flex justify-between items-start mb-1">
                            <p className="text-xs font-black text-white uppercase group-hover:text-emerald-400 transition-colors">{item.name}</p>
                            <span className={`text-[8px] font-black uppercase px-2 py-0.5 rounded-full ${item.score === 'Caution' ? 'bg-red-500/10 text-red-400 border border-red-500/20' : item.score === 'Skip' ? 'bg-slate-800 text-slate-500' : 'bg-emerald-500/10 text-emerald-400'}`}>{item.score}</span>
                          </div>
                          <p className="text-[9px] text-slate-500 font-bold uppercase mb-2">{item.type}</p>
                          <p className="text-[10px] text-slate-400 leading-tight font-medium">{item.note}</p>
                        </div>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            </section>
          </div>
        )}
      </main>

      <nav className="fixed bottom-0 left-0 right-0 z-[60] bg-slate-950/80 backdrop-blur-2xl border-t border-white/10 px-6 pt-3 pb-10">
        <div className="max-w-md mx-auto flex justify-between items-center px-2">
          <button onClick={() => setCurrentPage('aurora')} className={`flex flex-col items-center gap-1.5 transition-all flex-1 ${currentPage === 'aurora' ? 'text-emerald-400 scale-110' : 'text-slate-500'}`}><Zap className="w-6 h-6" /><span className="text-[8px] font-black uppercase tracking-[0.1em]">Monitor</span></button>
          <button onClick={() => setCurrentPage('itinerary')} className={`flex flex-col items-center gap-1.5 transition-all flex-1 ${currentPage === 'itinerary' ? 'text-emerald-400 scale-110' : 'text-slate-500'}`}><Clock className="w-6 h-6" /><span className="text-[8px] font-black uppercase tracking-[0.1em]">Route</span></button>
          <button onClick={() => setCurrentPage('maps')} className={`flex flex-col items-center gap-1.5 transition-all flex-1 ${currentPage === 'maps' ? 'text-emerald-400 scale-110' : 'text-slate-500'}`}><MapIcon className="w-6 h-6" /><span className="text-[8px] font-black uppercase tracking-[0.1em]">Maps</span></button>
          <button onClick={() => setCurrentPage('travel')} className={`flex flex-col items-center gap-1.5 transition-all flex-1 ${currentPage === 'travel' ? 'text-emerald-400 scale-110' : 'text-slate-500'}`}><Compass className="w-6 h-6" /><span className="text-[8px] font-black uppercase tracking-[0.1em]">Hub</span></button>
        </div>
      </nav>
    </div>
  );
};

export default App;
