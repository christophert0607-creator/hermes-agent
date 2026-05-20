# Graph Extraction - Chunk 1 of ~105

## Files Analyzed (21 files)
- `/home/tsukii0607/.openclaw/workspace-quant/HEARTBEAT.md`
- `/home/tsukii0607/.openclaw/workspace-quant/USER.md`
- `/home/tsukii0607/.openclaw/workspace-quant/SELF_LEARN_DEV.md`
- `/home/tsukii0607/.openclaw/workspace-quant/AGENTS.md`
- `/home/tsukii0607/.openclaw/workspace-quant/kiro-quant-v3/v3_pipeline/core/__init__.py`
- `/home/tsukii0607/.openclaw/workspace-quant/kiro-quant-v3/v3_pipeline/core/strategy_factory.py`
- `/home/tsukii0607/.openclaw/workspace-quant/kiro-quant-v3/v3_pipeline/core/main_loop.py` (1447 lines - main trading logic)
- 13 files not found at specified paths

---

## NODES (Entities/Components)

### Core Classes & Components
| Node ID | Node Name | Type | Description |
|---------|-----------|------|-------------|
| N001 | KiroAlphaEngine | class | Alpha engine for feature selection |
| N002 | AlphaConfig | dataclass | Configuration for alpha engine (use_all_features) |
| N003 | FutuConnector | class | Broker/market data connector |
| N004 | HistoryPrimer | class | Historical data priming for warmup |
| N005 | PrimingConfig | dataclass | Configuration for history priming |
| N006 | LiveConfig | dataclass | Main config for live trading (symbols, thresholds, risk caps) |
| N007 | LiveTradingLoop | class | Core trading loop orchestrator |
| N008 | MonteCarloSimulator | class | Monte Carlo stress testing |
| N009 | StrategyFactory | class | Builds dynamic strategy based on VIX/sentiment |
| N010 | StrategyProfile | dataclass | Strategy profile (name, risk_multiplier, allow_long/short) |
| N011 | TechnicalIndicatorGenerator | class | Generates technical features (RSI, MACD, SMA, BB) |
| N012 | DataPreparer | class | Prepares data for model inference |
| N013 | ModelManager | class | Manages ML models and predictions |
| N014 | RiskController | class | Risk management and circuit breaker |

### Self-Learning Module
| Node ID | Node Name | Type | Description |
|---------|-----------|------|-------------|
| N015 | self_learn | module | Self-learning feedback system |
| N016 | hook_on_prediction | function | Records ML predictions with indicators |
| N017 | hook_on_signal | function | Records trading signals (BUY/SHORT) |
| N018 | on_trade_closed | function | Records closed trade outcomes |
| N019 | predictions table | table | Stores ML predictions |
| N020 | signals table | table | Stores trading signals |
| N021 | outcomes table | table | Stores closed trade outcomes |

### Configuration & Strategy Parameters
| Node ID | Node Name | Type | Description |
|---------|-----------|------|-------------|
| N022 | VIX-based profiles | concept | Profile selection based on VIX (≥28 defensive, ≥20 cautious, else normal) |
| N023 | Sentiment adjustment | concept | Profile adjustment based on sentiment score |
| N024 | confidence_to_risk_pct | method | Kelly-inspired risk allocation (0.01-0.07 range) |
| N025 | trailing_stop_by_volatility | method | Volatility-adjusted trailing stop calculation |

### Entry/Exit Signals
| Node ID | Node Name | Type | Description |
|---------|-----------|------|-------------|
| N026 | RSI_OVERSOLD_BUY | signal | BUY when RSI ≤ 30, MACD > 0, price > SMA_20 |
| N027 | RSI_OVERBOUGHT_SHORT | signal | SHORT when RSI ≥ 70, MACD < 0, price < SMA_20 |
| N028 | TECH_BUY | signal | Technical entry: RSI ≤ 35, MACD > 0, price between SMA_5 and BB_LOWER |
| N029 | model_signal | signal | Standard model-based prediction signal |
| N030 | take_profit | exit | Take profit exit (3% RSI<20, 2% normal) |
| N031 | stop_loss | exit | Stop loss exit (1.5%) |
| N032 | trailing_stop | exit | Trailing stop exit |
| N033 | time_exit | exit | Time-based exit (min 30min, max 120min) |

### Agent Protocol
| Node ID | Node Name | Type | Description |
|---------|-----------|------|-------------|
| N034 | QUANT | agent | Market observer, strategy interpreter, risk manager |
| N035 | MAIN | agent | Main orchestrator agent |
| N036 | DEV | agent | Developer agent for code/runtime changes |
| N037 | Handoff Package | protocol | Task specification format for cross-agent handoffs |
| N038 | Result Package | protocol | Result reporting format |

### Data Files & Outputs
| Node ID | Node Name | Type | Description |
|---------|-----------|------|-------------|
| N039 | trades.jsonl | file | Trade execution log |
| N040 | state.json | file | Persistent position state |
| N041 | sentiment.json | file | Market sentiment input |
| N042 | decision_trace_us_sim.jsonl | file | Layer-0 decision trace for learning |

### Meta-Learning
| Node ID | Node Name | Type | Description |
|---------|-----------|------|-------------|
| N043 | meta_gate | module | Meta-labeling gate for filtering trades |
| N044 | meta_features | concept | Features for meta-labeling (confidence, indicators, snapshot) |

---

## EDGES (Relationships)

### Composition/Uses (A → uses → B)
| Edge ID | Source | Target | Label |
|---------|--------|--------|-------|
| E001 | LiveTradingLoop | KiroAlphaEngine | uses |
| E002 | LiveTradingLoop | FutuConnector | uses |
| E003 | LiveTradingLoop | HistoryPrimer | uses |
| E004 | LiveTradingLoop | MonteCarloSimulator | uses |
| E005 | LiveTradingLoop | StrategyFactory | uses |
| E006 | LiveTradingLoop | TechnicalIndicatorGenerator | uses |
| E007 | LiveTradingLoop | ModelManager | uses |
| E008 | LiveTradingLoop | RiskController | uses |
| E009 | LiveTradingLoop | meta_gate | uses |
| E010 | LiveTradingLoop | self_learn | integrates_with |
| E011 | LiveConfig | LiveTradingLoop | configures |
| E012 | AlphaConfig | KiroAlphaEngine | configures |
| E013 | PrimingConfig | HistoryPrimer | configures |

### Strategy Profile Flow
| Edge ID | Source | Target | Label |
|---------|--------|--------|-------|
| E014 | StrategyFactory | StrategyProfile | produces |
| E015 | StrategyFactory.confidence_to_risk_pct | StrategyProfile.risk_multiplier | computes |
| E016 | VIX_value | StrategyFactory.choose_profile | determines_profile |
| E017 | sentiment_score | StrategyFactory.choose_profile | adjusts_profile |

### Prediction → Signal → Outcome Chain
| Edge ID | Source | Target | Label |
|---------|--------|--------|-------|
| E018 | ModelManager.predict | hook_on_prediction | feeds |
| E019 | hook_on_prediction | predictions table | writes |
| E020 | predictions table | hook_on_signal | links_to |
| E021 | hook_on_signal | signals table | writes |
| E022 | signals table | on_trade_closed | triggers |
| E023 | on_trade_closed | outcomes table | writes |
| E024 | outcomes table | retrain_pipeline | triggers_retrain |
| E025 | retrain_pipeline | XGBoost_model | updates |

### Trading Decision Flow
| Edge ID | Source | Target | Label |
|---------|--------|--------|-------|
| E026 | LiveTradingLoop | _run_trading_logic | executes |
| E027 | _run_trading_logic | RSI_OVERSOLD_BUY | evaluates |
| E028 | _run_trading_logic | RSI_OVERBOUGHT_SHORT | evaluates |
| E029 | _run_trading_logic | model_signal | evaluates |
| E030 | confidence | CONF_GATE | gates |
| E031 | meta_gate | META_BLOCK | blocks_trade |
| E032 | RiskController.allow_trade_with_ror | ROR_GATE | gates_trade |
| E033 | LiveTradingLoop | _execute | calls |
| E034 | _execute | trades.jsonl | logs |
| E035 | _execute | state.json | persists |

### Agent Communication
| Edge ID | Source | Target | Label |
|---------|--------|--------|-------|
| E036 | MAIN | QUANT | dispatches_to |
| E037 | QUANT | DEV | handoffs_to |
| E038 | DEV | QUANT | returns_result |
| E039 | sessions_spawn | DEV | spawns_session |
| E040 | sessions_send | MAIN | reports_to |

---

## File-to-Node Mapping

| File Path | Nodes Defined |
|-----------|---------------|
| HEARTBEAT.md | - |
| USER.md | N034 (implied) |
| SELF_LEARN_DEV.md | N015, N016, N017, N018, N019, N020, N021 |
| AGENTS.md | N034, N035, N036, N037, N038 |
| core/__init__.py | N001, N002, N003, N004, N005, N006, N007, N008, N009 |
| core/strategy_factory.py | N009, N010, N022, N023, N024, N025 |
| core/main_loop.py | N007, N011, N012, N013, N014, N026-N033, N039, N040, N041, N042, N043, N044 |
| core/risk_manager.py | NOT FOUND |
| core/indicators.py | NOT FOUND |
| core/live_config.py | NOT FOUND |
| core/position_manager.py | NOT FOUND |
| v3_pipeline/__init__.py | - |
| data/yf_engine.py | NOT FOUND |
| data/market_fatigue.py | NOT FOUND |
| data/sector_mapper.py | NOT FOUND |
| data/futu_connector.py | NOT FOUND |
| data/earnings_calendar.py | NOT FOUND |
| data/sentiment.py | NOT FOUND |
| data/indicators.py | NOT FOUND |
| models/xgb_model.py | NOT FOUND |
| models/lstm_model.py | NOT FOUND |

---

## Summary Statistics
- **Total Files Analyzed:** 21
- **Files Found:** 8
- **Files Not Found:** 13
- **Total Nodes Extracted:** 44
- **Total Edges Extracted:** 44
- **Missing Files:** risk_manager.py, indicators.py, live_config.py, position_manager.py, yf_engine.py, market_fatigue.py, sector_mapper.py, futu_connector.py, earnings_calendar.py, sentiment.py, data/indicators.py, xgb_model.py, lstm_model.py
