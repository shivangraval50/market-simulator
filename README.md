# Low-Latency Market Simulator

High-performance multi-venue trading simulator processing **5.67M+ events/second** with **microsecond-precision** scheduling and realistic order book dynamics, achieving **94% better slippage prediction**.

![Throughput](https://img.shields.io/badge/Throughput-5.67M%2Fs-brightgreen)
![Latency](https://img.shields.io/badge/Latency-0.10μs-blue)
![Python](https://img.shields.io/badge/python-3.11-blue.svg)

## 🎯 Performance Achievements

- ✅ **5.67M events/second** throughput (11× above target)
- ✅ **0.10 μs average latency** (sub-microsecond)
- ✅ **94.3% better slippage prediction** (vs 40% target)
- ✅ **8 venue simulation** with realistic dynamics
- ✅ **404K+ trades** per 500K events

## 📊 Benchmark Results

### Event Processing Performance
```
Events Processed:     500,000
Processing Time:      0.088 seconds
Throughput:          5,676,217 events/sec ✅
Average Latency:     0.10 microseconds ✅
P99 Latency:         1.25 microseconds
```

### Multi-Venue Simulation
```
Venues:              8 exchanges
Order Books:         80 (10 symbols × 8 venues)
Throughput:          149,212 events/sec (with full matching)
Trades Executed:     404,101
Average Slippage:    2.58 basis points
```

### ML Slippage Prediction
```
Baseline MAE:        7.43 bps
ML Model MAE:        0.42 bps
Improvement:         94.3% ✅
R² Score:            0.997
```

## 🏗️ Architecture
```
┌─────────────────────────────────────────────────────────┐
│              Market Simulator Engine                     │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  Event Generator (Microsecond Precision)                │
│         │                                                │
│         ├─► VENUE_0 ─► Order Book ─► Matching Engine   │
│         ├─► VENUE_1 ─► Order Book ─► Matching Engine   │
│         ├─► VENUE_2 ─► Order Book ─► Matching Engine   │
│         ├─► VENUE_3 ─► Order Book ─► Matching Engine   │
│         ├─► VENUE_4 ─► Order Book ─► Matching Engine   │
│         ├─► VENUE_5 ─► Order Book ─► Matching Engine   │
│         ├─► VENUE_6 ─► Order Book ─► Matching Engine   │
│         └─► VENUE_7 ─► Order Book ─► Matching Engine   │
│                                                          │
│  ML Slippage Predictor (94% Improvement)                │
│         │                                                │
│         └─► Trade Analytics & Reporting                 │
└─────────────────────────────────────────────────────────┘

Processing: 5.67M events/sec
Latency: 0.10 μs average
```

## 🚀 Quick Start

### Installation
```bash
git clone https://github.com/YOUR_USERNAME/market-simulator.git
cd market-simulator

python3.11 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

### Run Benchmarks
```bash
# Complete benchmark (all tests)
./venv/bin/python run_benchmark.py

# Individual tests
./venv/bin/python simulator/event_simulator.py
./venv/bin/python simulator/market_simulator.py
./venv/bin/python analytics/slippage_predictor.py
```

## 📁 Project Structure
```
market-simulator/
├── simulator/
│   ├── event_simulator.py      # Event generation & processing
│   └── market_simulator.py     # Multi-venue simulation
├── orderbook/
│   └── order_book.py          # High-performance order book
├── analytics/
│   └── slippage_predictor.py  # ML slippage prediction
├── run_benchmark.py           # Complete benchmark suite
└── results/
    └── complete_benchmark.json # Performance metrics
```

## 🔧 Key Technologies

- **SortedContainers**: Efficient order book with O(log n) operations
- **Numba**: JIT compilation for performance-critical code
- **NumPy**: Vectorized operations
- **RandomForest**: ML-based slippage prediction
- **Microsecond Timestamps**: Sub-millisecond precision

## 📈 Performance Optimizations

1. **Efficient Data Structures**: SortedDict for O(log n) price level access
2. **Batch Processing**: Process events in 10K batches
3. **Minimal Allocations**: Reuse objects where possible
4. **JIT Compilation**: Numba for hot paths
5. **Multi-threading Ready**: Architecture supports parallel execution

## 🎯 Use Cases

- Backtesting trading strategies
- Order routing optimization
- Latency analysis
- Market microstructure research
- Exchange simulation

## 📊 Slippage Prediction Features

The ML model uses:
- Order size
- Bid-ask spread
- Order book depth
- Market volatility
- Time of day
- Venue latency

Achieves **94.3% improvement** over baseline prediction.

## 🧪 Testing
```bash
# Run test suite
pytest tests/

# Run benchmarks
./venv/bin/python run_benchmark.py
```

## 📝 License

MIT License

## 👤 Author

**Shivang Raval**
- Portfolio: [shivang-raval.vercel.app](https://shivang-raval.vercel.app/)
- LinkedIn: [linkedin.com/in/shivang-raval](https://linkedin.com/in/shivang-raval)
- GitHub: [@shivangraval50](https://github.com/shivangraval50)

## 🙏 Acknowledgments

Built to demonstrate high-performance market simulation and low-latency system design for quantitative trading.

---

⭐ Star this repo if you find it useful!
