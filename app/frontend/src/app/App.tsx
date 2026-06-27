import { Calculator as CalcIcon } from 'lucide-react';
import { useState, useEffect } from 'react';

export default function App() {
  const [weight, setWeight] = useState('');
  const [metalType, setMetalType] = useState('gold');
  const [karat, setKarat] = useState('14');
  const [showResult, setShowResult] = useState(false);
  const [estimateResult, setEstimateResult] = useState<any>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const [lastUpdated, setLastUpdated] = useState('');



const handleCalculate = async () => {
  if (!weight) return;

  setIsLoading(true);
  setError('');
  setShowResult(false);

  try {
    const response = await fetch('https://g-s-estimator-production.up.railway.app/estimate', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        metal_type: metalType,
        weight: Number(weight),
        weight_unit: 'grams',
        purity: metalType === 'gold' ? `${karat}k` : karat,
        target_currency: 'USD',
      }),
    });

    const data = await response.json();


if (!response.ok) {

  throw new Error(data.detail);

}



    if (!response.ok) {
      throw new Error(data.detail || 'Something went wrong.');
    }

    setEstimateResult(data);
    setShowResult(true);
  } catch (err: any) {
    setError(err.message);
  } finally {
    setIsLoading(false);
  }
};


  const [goldPrice, setGoldPrice] = useState(0);
  const [silverPrice, setSilverPrice] = useState(0);

  // Mock data - in production, this would come from after we update all necessary info first.
  const goldChange = +12.30;
  const goldChangePercent = +0.52;

  const silverChange = -0.15;
  const silverChangePercent = -0.50;


  useEffect(() => {
  const fetchPrices = async () => {
    const response = await fetch('https://g-s-estimator-production.up.railway.app/prices');
    const data = await response.json();

    setGoldPrice(data.gold);
    setSilverPrice(data.silver);
    setLastUpdated(data.last_updated);
  };

  fetchPrices();
}, []);



  const themeColors = metalType === 'gold'
    ? {
        bg: 'bg-gradient-to-br from-amber-50 via-orange-50 to-yellow-50',
        cardBg: 'from-stone-900 to-stone-800',
        border: 'border-amber-600',
        borderLight: 'border-amber-700',
        accent: 'from-amber-500 to-yellow-600',
        accentHover: 'hover:from-amber-600 hover:to-yellow-700',
        accentBorder: 'border-amber-400',
        text: 'text-amber-50',
        textSecondary: 'text-amber-100',
        textTertiary: 'text-amber-200',
        iconBg: 'from-amber-600 to-yellow-600',
        resultBg: 'from-amber-400 to-yellow-500',
        resultBorder: 'border-amber-300',
        inputBg: 'bg-stone-800',
        inputText: 'text-amber-50',
        inputPlaceholder: 'placeholder-amber-800',
      }
    : {
        bg: 'bg-gradient-to-br from-slate-100 via-gray-100 to-stone-100',
        cardBg: 'from-slate-50 to-white',
        border: 'border-slate-300',
        borderLight: 'border-slate-300',
        accent: 'from-slate-400 to-slate-600',
        accentHover: 'hover:from-slate-500 hover:to-slate-700',
        accentBorder: 'border-slate-300',
        text: 'text-slate-800',
        textSecondary: 'text-slate-700',
        textTertiary: 'text-slate-600',
        iconBg: 'from-slate-400 to-slate-600',
        resultBg: 'from-slate-200 to-slate-300',
        resultBorder: 'border-slate-300',
        inputBg: 'bg-white',
        inputText: 'text-slate-900',
        inputPlaceholder: 'placeholder-slate-400',
      };



  return (
    <div className={`size-full ${themeColors.bg} p-8 transition-colors duration-500`}>
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl mb-2 text-stone-900">G&S Consultations</h1>
          <p className="text-stone-600">Metal prices are based on live market spot pricing and are for informational purposes only.</p>
        </div>

        {/* CTA Buttons */}
        <div className="grid md:grid-cols-3 gap-4 mb-8">
          <button className={`bg-gradient-to-br ${themeColors.accent} ${themeColors.accentHover} text-stone-900 font-semibold py-4 px-6 rounded-xl shadow-lg transition-all border-2 ${themeColors.accentBorder}`}>
            Get Professional Appraisal
          </button>
          <button className={`bg-gradient-to-br ${themeColors.accent} ${themeColors.accentHover} text-stone-900 font-semibold py-4 px-6 rounded-xl shadow-lg transition-all border-2 ${themeColors.accentBorder}`}>
            Sell Your Jewelry
          </button>
          <button className={`bg-gradient-to-br ${themeColors.accent} ${themeColors.accentHover} text-stone-900 font-semibold py-4 px-6 rounded-xl shadow-lg transition-all border-2 ${themeColors.accentBorder}`}>
            Make Custom Pieces
          </button>
        </div>

                {/* Price Cards */}
        <div className="grid md:grid-cols-2 gap-6 mb-8">
          {/* Gold Card */}
          <div className={`bg-gradient-to-br ${themeColors.cardBg} rounded-2xl p-6 shadow-xl border-2 ${themeColors.border} transition-all duration-500`}>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 rounded-full bg-gradient-to-br from-yellow-400 to-amber-600 flex items-center justify-center shadow-lg">
                <div className="w-5 h-5 rounded-full bg-gradient-to-br from-yellow-200 to-amber-400"></div>
              </div>
              <div>
                <h2 className={`text-lg ${themeColors.text} transition-colors duration-500`}>Gold</h2>
                <p className={`text-xs ${themeColors.textSecondary} transition-colors duration-500`}>XAU/USD per oz</p>
              </div>
            </div>

            <div className={`text-3xl ${themeColors.text} transition-colors duration-500`}>
              ${goldPrice.toFixed(2)}
            </div>

            {lastUpdated && (
              <p className={`text-xs ${themeColors.textSecondary} mt-3 transition-colors duration-500`}>
                Updated{" "}
                {new Date(lastUpdated).toLocaleDateString("en-US", {
                  month: "long",
                  day: "numeric",
                  year: "numeric",
                })}{" "}
                at{" "}
                {new Date(lastUpdated).toLocaleTimeString("en-US", {
                  hour: "numeric",
                  minute: "2-digit",
                })}
              </p>
            )}
          </div>

          {/* Silver Card */}
          <div className={`bg-gradient-to-br ${themeColors.cardBg} rounded-2xl p-6 shadow-xl border-2 ${themeColors.border} transition-all duration-500`}>
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 rounded-full bg-gradient-to-br from-stone-300 to-stone-500 flex items-center justify-center shadow-lg">
                <div className="w-5 h-5 rounded-full bg-gradient-to-br from-stone-100 to-stone-300"></div>
              </div>
              <div>
                <h2 className={`text-lg ${themeColors.text} transition-colors duration-500`}>Silver</h2>
                <p className={`text-xs ${themeColors.textSecondary} transition-colors duration-500`}>XAG/USD per oz</p>
              </div>
            </div>

            <div className={`text-3xl ${themeColors.text} transition-colors duration-500`}>
              ${silverPrice.toFixed(2)}
            </div>

            {lastUpdated && (
              <p className={`text-xs ${themeColors.textSecondary} mt-3 transition-colors duration-500`}>
                Updated{" "}
                {new Date(lastUpdated).toLocaleDateString("en-US", {
                  month: "long",
                  day: "numeric",
                  year: "numeric",
                })}{" "}
                at{" "}
                {new Date(lastUpdated).toLocaleTimeString("en-US", {
                  hour: "numeric",
                  minute: "2-digit",
                })}
              </p>
            )}
          </div>
        </div>
        {/* Calculator Section */}
        <div className={`bg-gradient-to-br ${themeColors.cardBg} rounded-2xl p-8 shadow-xl border-2 ${themeColors.border} mb-8 transition-all duration-500`}>
          <div className="flex items-center gap-3 mb-6">
            <div className={`w-14 h-14 rounded-full bg-gradient-to-br ${metalType === 'gold' ? 'from-amber-400 to-yellow-500' : 'from-slate-300 to-slate-500'} flex items-center justify-center shadow-xl transition-all duration-500`}>
              <CalcIcon className={`${metalType === 'gold' ? 'text-stone-900' : 'text-white'} transition-colors duration-500`} size={28} />
            </div>
            <div>
              <h2 className={`text-2xl ${themeColors.text} transition-colors duration-500`}>Value Calculator</h2>
              <p className={`text-sm ${themeColors.textSecondary} transition-colors duration-500`}>
                Calculate the value of your precious metals
              </p>
         <div>
      </div>
    </div> 
        </div>
    

          <div className="grid md:grid-cols-2 gap-8">
            {/* Left side - Inputs */}
            <div className="space-y-6">
              {/* Metal Type Selection */}
              <div>
                <label className={`block text-sm font-medium ${themeColors.textSecondary} mb-2 transition-colors duration-500`}>
                  Metal Type
                </label>
                <div className="grid grid-cols-2 gap-3">
                  <button
                    onClick={() => {
                      setMetalType('gold');
                      setShowResult(false);
                    }}
                    className={`py-3 px-4 rounded-lg border-2 transition-all ${
                      metalType === 'gold'
                        ? 'border-amber-400 bg-gradient-to-br from-yellow-400 to-amber-500 text-stone-900'
                        : 'border-amber-700 bg-stone-800 text-amber-100 hover:border-amber-600'
                    }`}
                  >
                    <div className="flex items-center justify-center gap-2">
                      <div className="w-4 h-4 rounded-full bg-gradient-to-br from-yellow-300 to-amber-600 shadow-md"></div>
                      <span className="font-medium">Gold</span>
                    </div>
                  </button>
                  <button
                    onClick={() => {
                      setMetalType('silver');
                      setShowResult(false);
                    }}
                    className={`py-3 px-4 rounded-lg border-2 transition-all ${
                      metalType === 'silver'
                        ? 'border-slate-400 bg-gradient-to-br from-slate-200 to-slate-400 text-stone-900'
                        : metalType === 'gold'
                        ? 'border-amber-700 bg-stone-800 text-amber-100 hover:border-amber-600'
                        : 'border-slate-300 bg-slate-50 text-slate-700 hover:border-slate-400'
                    }`}
                  >
                    <div className="flex items-center justify-center gap-2">
                      <div className="w-4 h-4 rounded-full bg-gradient-to-br from-slate-200 to-slate-500 shadow-md"></div>
                      <span className="font-medium">Silver</span>
                    </div>
                  </button>
                </div>
              </div>

              {/* Weight Input */}
              <div>
                <label htmlFor="weight" className={`block text-sm font-medium ${themeColors.textSecondary} mb-2 transition-colors duration-500`}>
                  Weight (grams)
                </label>
                <input
                  id="weight"
                  type="number"
                  value={weight}
                  onChange={(e) => setWeight(e.target.value)}
                  placeholder="Enter weight in grams"
                  className={`w-full px-4 py-3 border-2 ${themeColors.borderLight} rounded-lg focus:outline-none focus:ring-2 focus:ring-${metalType === 'gold' ? 'amber' : 'slate'}-500 focus:border-${metalType === 'gold' ? 'amber' : 'slate'}-500 ${themeColors.inputBg} ${themeColors.inputText} ${themeColors.inputPlaceholder} transition-all duration-500`}
                  step="0.01"
                  min="0"
                />
              </div>

              {/* Karat/Purity Selection */}
              <div>
                <label htmlFor="karat" className={`block text-sm font-medium ${themeColors.textSecondary} mb-2 transition-colors duration-500`}>
                  {metalType === 'gold' ? 'Karat' : 'Purity'}
                </label>
                <select
                  id="karat"
                  value={karat}
                  onChange={(e) => setKarat(e.target.value)}
                  className={`w-full px-4 py-3 border-2 ${themeColors.borderLight} rounded-lg focus:outline-none focus:ring-2 focus:ring-${metalType === 'gold' ? 'amber' : 'slate'}-500 focus:border-${metalType === 'gold' ? 'amber' : 'slate'}-500 ${themeColors.inputBg} ${themeColors.inputText} transition-all duration-500`}
                >
                  {metalType === 'gold' ? (
                    <>
                      <option value="10">10 Karat (41.7%)</option>
                      <option value="14">14 Karat (58.3%)</option>
                      <option value="18">18 Karat (75.0%)</option>
                      <option value="22">22 Karat (91.7%)</option>
                      <option value="24">24 Karat (99.9%)</option>
                    </>
                  ) : (
                    <>
                      <option value="800">800 Silver (80.0%)</option>
                      <option value="900">900 Silver (90.0%)</option>
                      <option value="925">925 Sterling (92.5%)</option>
                      <option value="950">950 Silver (95.0%)</option>
                      <option value="999">999 Fine (99.9%)</option>
                    </>
                  )}
                </select>
              </div>

              {/* Calculate Button */}
              <button
                onClick={handleCalculate}
                disabled={!weight || isLoading}
                className={`w-full bg-gradient-to-br ${themeColors.accent} ${themeColors.accentHover} disabled:from-stone-700 disabled:to-stone-600 disabled:text-stone-400 disabled:cursor-not-allowed text-stone-900 font-semibold py-4 px-6 rounded-xl shadow-lg transition-all border-2 ${themeColors.accentBorder} disabled:border-stone-500 duration-500`}
              >
                {isLoading ? 'Calculating...' : 'Calculate Value'}
              </button>        
              {error && (
                <p className="text-red-400 text-sm mt-3 text-center">
                  {error}
                </p>
              )}    
              </div>

            {/* Right side - How It Works */}
            <div>
              <div className={`${metalType === 'gold' ? 'bg-stone-800/50' : 'bg-slate-100'} border-2 ${themeColors.borderLight} rounded-xl p-6 transition-all duration-500`}>
                <div className="mb-6">
                  <h3 className={`text-lg font-semibold ${themeColors.text} mb-2 transition-colors duration-500`}>How It Works</h3>
                  <div className={`h-px ${themeColors.borderLight.replace('border-', 'bg-')} transition-colors duration-500`}></div>
                </div>

                <div className="space-y-6">
                  {/* Step 1 */}
                  <div className="flex gap-4">
                    <div className={`w-10 h-10 bg-gradient-to-br ${themeColors.iconBg} rounded-full flex items-center justify-center flex-shrink-0 shadow-lg transition-all duration-500`}>
                      <span className={`${metalType === 'gold' ? 'text-stone-900' : 'text-white'} text-lg font-bold transition-colors duration-500`}>1</span>
                    </div>
                    <div>
                      <h4 className={`font-semibold ${themeColors.text} mb-1 transition-colors duration-500`}>Select Metal Type</h4>
                      <p className={`text-sm ${themeColors.textSecondary} transition-colors duration-500`}>
                        Choose between gold or silver based on your jewelry
                      </p>
                    </div>
                  </div>

                  {/* Step 2 */}
                  <div className="flex gap-4">
                    <div className={`w-10 h-10 bg-gradient-to-br ${themeColors.iconBg} rounded-full flex items-center justify-center flex-shrink-0 shadow-lg transition-all duration-500`}>
                      <span className={`${metalType === 'gold' ? 'text-stone-900' : 'text-white'} text-lg font-bold transition-colors duration-500`}>2</span>
                    </div>
                    <div>
                      <h4 className={`font-semibold ${themeColors.text} mb-1 transition-colors duration-500`}>Enter Details</h4>
                      <p className={`text-sm ${themeColors.textSecondary} transition-colors duration-500`}>
                        Input weight in grams and select the karat or purity level
                      </p>
                    </div>
                  </div>

                  {/* Step 3 */}
                  <div className="flex gap-4">
                    <div className={`w-10 h-10 bg-gradient-to-br ${themeColors.iconBg} rounded-full flex items-center justify-center flex-shrink-0 shadow-lg transition-all duration-500`}>
                      <span className={`${metalType === 'gold' ? 'text-stone-900' : 'text-white'} text-lg font-bold transition-colors duration-500`}>3</span>
                    </div>
                    <div>
                      <h4 className={`font-semibold ${themeColors.text} mb-1 transition-colors duration-500`}>Get Your Estimate</h4>
                      <p className={`text-sm ${themeColors.textSecondary} transition-colors duration-500`}>
                        Click calculate to see your estimated value and payout ranges
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          </div>

        {/* Estimated Value Results */}
        {showResult && estimateResult && (
          <div className={`bg-gradient-to-br ${themeColors.cardBg} border-2 ${themeColors.borderLight} rounded-xl p-8 mb-8 transition-all duration-500`}>
            <div className="grid md:grid-cols-3 gap-6">
              {/* Main Estimated Value */}
              <div className={`bg-gradient-to-br ${themeColors.resultBg} border-2 ${themeColors.resultBorder} rounded-xl p-6 shadow-xl transition-all duration-500`}>
                <p className="text-sm text-stone-800 mb-2">Estimated Value</p>
                <p className="text-4xl font-bold text-stone-900 mb-3">
                  ${estimateResult.estimated_value.toFixed(2)}
                </p>
                <p className="text-xs text-stone-700">
                  Based on current live market pricing.
                </p>
              </div>

              {/* Dealer Payout Ranges */}
              <div className={`${metalType === 'gold' ? 'bg-stone-800/50' : 'bg-slate-100'} border-2 ${themeColors.borderLight} rounded-xl p-6 transition-all duration-500`}>
                <p className={`text-sm ${themeColors.textSecondary} mb-4 font-semibold transition-colors duration-500`}>Dealer Payout Ranges</p>
                <div className="space-y-3">
                  <div className="flex justify-between items-center">
                    <span className={`${themeColors.textTertiary} text-sm transition-colors duration-500`}>Low:</span>
                    <span className={`${themeColors.text} font-semibold transition-colors duration-500`}>${(estimateResult.estimated_value * 0.81).toFixed(0)}</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className={`${themeColors.textTertiary} text-sm transition-colors duration-500`}>Average:</span>
                    <span className={`${themeColors.text} font-semibold transition-colors duration-500`}>${(estimateResult.estimated_value * 0.89).toFixed(0)}</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className={`${themeColors.textTertiary} text-sm transition-colors duration-500`}>High:</span>
                    <span className={`${themeColors.text} font-semibold transition-colors duration-500`}>${(estimateResult.estimated_value * 0.97).toFixed(0)}</span>
                  </div>
                </div>
              </div>

              {/* Estimation Notes */}
              <div className={`${metalType === 'gold' ? 'bg-stone-800/50' : 'bg-slate-100'} border-2 ${themeColors.borderLight} rounded-xl p-6 transition-all duration-500`}>
                <div className="mb-3">
                  <h4 className={`text-sm font-semibold ${themeColors.text} mb-2 transition-colors duration-500`}>Estimation Notes</h4>
                  <div className={`h-px ${themeColors.borderLight.replace('border-', 'bg-')} transition-colors duration-500`}></div>
                </div>
                <p className={`text-xs ${themeColors.textSecondary} mb-3 transition-colors duration-500`}>
                  Final offers may vary based on:
                </p>
                <ul className={`space-y-1.5 text-xs ${themeColors.textTertiary} transition-colors duration-500`}>
                  <li className="flex items-start gap-2">
                    <span className={`${metalType === 'gold' ? 'text-amber-500' : 'text-slate-400'} mt-0.5 transition-colors duration-500`}>•</span>
                    <span>Style & craftsmanship</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <span className={`${metalType === 'gold' ? 'text-amber-500' : 'text-slate-400'} mt-0.5 transition-colors duration-500`}>•</span>
                    <span>Link complexity</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <span className={`${metalType === 'gold' ? 'text-amber-500' : 'text-slate-400'} mt-0.5 transition-colors duration-500`}>•</span>
                    <span>Stone settings</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <span className={`${metalType === 'gold' ? 'text-amber-500' : 'text-slate-400'} mt-0.5 transition-colors duration-500`}>•</span>
                    <span>Brand value</span>
                  </li>
                  <li className="flex items-start gap-2">
                    <span className={`${metalType === 'gold' ? 'text-amber-500' : 'text-slate-400'} mt-0.5 transition-colors duration-500`}>•</span>
                    <span>Condition</span>
                  </li>
                </ul>
              </div>
            </div>
          </div>
        )}

        {/* Footer */}
        <footer className={`bg-gradient-to-br ${themeColors.cardBg} border-t-2 ${themeColors.border} rounded-xl p-8 mt-8 transition-all duration-500`}>
          <div className="text-center space-y-4">
            <div className="flex flex-wrap justify-center gap-6 text-sm">
              <a href="#" className={`${themeColors.textSecondary} hover:${themeColors.text} transition-colors`}>
                Terms of Service
              </a>
              <a href="#" className={`${themeColors.textSecondary} hover:${themeColors.text} transition-colors`}>
                Privacy Policy
              </a>
              <a href="#" className={`${themeColors.textSecondary} hover:${themeColors.text} transition-colors`}>
                Contact
              </a>
              <a href="#" className={`${themeColors.textSecondary} hover:${themeColors.text} transition-colors`}>
                Market Disclaimer
              </a>
            </div>
            <p className={`text-sm ${themeColors.textTertiary} transition-colors duration-500`}>
              © 2026 Precious Metals Calculator. All rights reserved.
            </p>
          </div>
        </footer>
      </div>
    </div>
  );
}  


