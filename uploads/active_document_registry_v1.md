# 《镇锁》项目现役文档清单 v1.0

> ⚠️ **冻结说明（2026-04-10）**：本文件自 2026-04-10 起转为 `legacy / frozen`，仅保留历史记录用途，不再作为自动加载、构建或人工引用的现役索引。  
> ⚠️ **现役入口**：请改用 `document_registry_v2.json`、`document_registry_v2.csv`、`document_registry_v2.md`、`core_document_manifest.json`、`archive_document_manifest.json`。  
> ⚠️ **已知问题**：本文件包含短文件名与真实物理文件不一致、`Shadow Archive Bible v1` 错配、`Phase 5 Closure` 误标现役、分层重复等问题；详见 `active_document_registry_validation_report_v1.md`。  
>
> **发布日期**: 2026-04-10  
> **说明**: 本文档用于治理《镇锁》ARG项目的文档版本漂移问题，明确各层级核心文档的有效性状态。所有开发与文案工作应以“现役”文档为准。

---

## 🔴 L1 - 核心设定层 (Constitution Layer)

| 文档名称 | 文件名 | 状态 | 备注 |
|----------|--------|------|------|
| Canon Bible v2 | `canon_bible_v2.md` | ✅ 现役 | 世界观最高准则 |
| Experience Bible v2 | `experience_bible_v2.md` | ✅ 现役 | 玩家体验与幕次定义 |
| RTB Bible v1 | `zhen_suo_retrieval_trigger_boundary_bible_v_1.md` | ✅ 现役 | 检索边界与触发词规范 |
| OA Bible v1 | `oa_bible_v1.md` | ✅ 现役 | OA层叙事基调 |
| Page Bible v2 (Batch 1+2) | `zhen_suo_page_bible_v2_batch*.md` | ✅ 现役 | 页面容器定义 |
| Page Design Bible v1 | `zhen_suo_page_design_bible_v1.md` | ✅ 现役 | UI/UX 全局规范 |
| IA Master Table v2 | `information_architecture_master_table_v2_*.md` | ✅ 现役 | 信息架构总表 |
| SSOT v1 | `page_id_visible_label_ssot.md` | ✅ 现役 | ID与可见标签唯一真理源 |
| Daoist Visual Bible v1 | `zhen_suo_daoist_visual_design_bible_v1.md` | ✅ 现役 | 道教视觉梯度规范 |
| Terminal Ending Bible v1 | `zhen_suo_terminal_ending_bible_v_1.md` | ✅ 现役 | 终局机制定义 |
| Forum Bible v1 | `zhen_suo_forum_bible_v1_batch2.md` | ✅ 现役 | 论坛层规则 |
| Shadow Archive Bible v1 | `zhen_suo_admin_shadow_archive_ia_page_bible_v1.md` | ✅ 现役 | 影子档案结构 |
| UI Component Spec v1 | `ui_component_specification_v1.md` | ✅ 现役 (已补齐) | **⚠️ 修复 P2-008**：UI 组件规范已从 Page Design Bible 中提取并独立成文。 |
| Evidence Packet Guide v1 | `shadow_archive_evidence_packet_design_guide_v1.md` | ✅ 现役 | 证据包设计规范 |
| Search Lexicon Bible v1 | `search_lexicon_bible_v1.md` | ❌ 已废弃 | 已由 RTB Bible v1 取代 |

---

## 🟢 L3 - 工程技术层 (Engineering Layer)

> **状态更新**：截至 2026-04-10，L3 层 15 份核心文档已全部落盘并完成一致性校验。

| 类别 | 文档名称 | 文件名 | 状态 |
|------|---------|--------|------|
| **基础架构** | Database Schema v1 | `database_schema_v1.md` | ✅ 现役 |
| | API Endpoint Definitions v1 | `api_endpoint_definitions_v1.md` | ✅ 现役 |
| | Data Flow Diagrams v1 | `data_flow_diagrams_v1.md` | ✅ 现役 |
| | Active Document Registry v1 | `active_document_registry_v1.md` | ✅ 现役 |
| | Deployment Checklist v1 | `deployment_checklist_v1.md` | ✅ 现役 |
| **交互与反馈** | UI Interaction Spec v1 | `ui_interaction_spec_v1.md` | ✅ 现役 |
| | UI Component Spec v1 | `ui_component_specification_v1.md` | ✅ 现役 |
| | Loading State Spec v1 | `loading_state_spec_v1.md` | ✅ 现役 |
| | Empty State Design v1 | `empty_state_design_v1.md` | ✅ 现役 |
| | Progress Visualization v1 | `progress_visualization_v1.md` | ✅ 现役 |
| | Animation Timeline v1 | `animation_timeline_v1.md` | ✅ 现役 |
| **运维与监控** | Performance Degradation Plan v1 | `performance_degradation_plan_v1.md` | ✅ 现役 |
| | Monitoring Metrics v1 | `monitoring_metrics_v1.md` | ✅ 现役 |
| | Maintenance Log Format v1 | `maintenance_log_format_v1.md` | ✅ 现役 |
| | Backup Strategy v1 | `backup_strategy_v1.md` | ✅ 现役 |

| 文档名称 | 文件名 | 状态 | 备注 |
|----------|--------|------|------|
| Phase 1 SR Copywriting | `zhen_suo_phase_1_sr_copywriting_v1.md` | ✅ 现役 | 搜索记录层文案 |
| Phase 1 CL Subpages | `9795c2aa-87f7-407b-88e3-f40ca9fce3b3_zhen_suo_phase_1_cl_subpages_copywriting_v1.md` | ✅ 现役 | 诊所子页面文案 |
| Phase 2 FR Copywriting | `zhen_suo_phase_2_fr_full_copywriting_v1.md` | ✅ 现役 | 论坛层文案 |
| Phase 3 AD/SA Copywriting | `zhen_suo_phase_3_ad_sa_copywriting_v1.md` | ✅ 现役 | 管理与影子档案文案 |
| Phase 4 OA Copywriting | `zhen_suo_phase_4_oa_copywriting_v1.md` | ✅ 现役 | OA层主文案 |
| Phase 4 OA Supplement | `phase_4_oa_supplement_b2_dnr.md` | ✅ 现役 | B2/DNR 真相页补充 |
| Phase 4 TM Copywriting | `zhen_suo_phase_4_tm_copywriting_v1.md` | ✅ 现役 | 终端层文案 |
| Phase 5 Closure | `phase_5_closure_copywriting_v1.md` | ✅ 现役 | 综合收束文案 |
| Phase 6 Polish | `zhen_suo_phase_6_polish_copywriting_v1.md` | ✅ 现役 | 全局润色文案 |
| Old Phase Drafts | `zhen_suo_phase_[1-4]_copywriting_v_1.md` | ❌ 已废弃 | 早期草稿，请勿引用 |

---

## 🟢 L3 - 工程技术层 (Engineering Layer)

| 文档名称 | 文件名 | 状态 | 备注 |
|----------|--------|------|------|
| Unified Gate Projection Spec v2 | `zhen_suo_unified_gate_projection_spec_v2.md` | ✅ 现役 | 门控与投影唯一规格 |
| Gate Logic Spec v1 | `gate_logic_spec_v1.md` | ❄️ legacy_frozen | 历史参考，不作为现役门控依据 |
| Fragment Collection Chain v1 | `fragment_collection_chain_v1.md` | ✅ 现役 | 碎片收集链定义 |
| PHX Dual-Channel v1 | `phx_dual_channel_mechanism_v1.md` | ✅ 现役 | 凤凰双通道机制 |
| Search Trigger Map v1 | `search_trigger_map_v1.md` | ✅ 现役 | 搜索词 → 页面/投影/兜底映射 |
| Error Handling Protocol v1 | `error_handling_protocol_v1.md` | ✅ 现役 | 搜索/门控/投影错误反馈协议 |
| Database Schema v1 | `database_schema_v1.md` | ✅ 现役 | 本地数据结构契约 |
| API Endpoint Defs v1 | `api_endpoint_definitions_v1.md` | ✅ 现役 | 前端接口定义（模拟） |
| Data Flow Diagrams v1 | `data_flow_diagrams_v1.md` | ✅ 现役 | 数据流转图谱 |
| UI Interaction Spec v1 | `ui_interaction_spec_v1.md` | ✅ 现役 | 交互细节规范 |
| Loading State Spec v1 | `loading_state_spec_v1.md` | ✅ 现役 | 加载与重试状态规范 |
| Empty State Design v1 | `empty_state_design_v1.md` | ✅ 现役 | 空结果与零数据态规范 |
| Progress Visualization v1 | `progress_visualization_v1.md` | ✅ 现役 | 多阶段解锁/推进状态可视化 |
| Error Handling Mechanism | `72e23f7a-1d24-4960-9db1-ffb2b8655c98_fe6d6ee7-152f-474e-a5a4-def5ea87ea45_error_handling_mechanism.md` | ✅ 现役 | 治理流程与工单错误机制 |
| Performance Degradation v1 | `performance_degradation_plan_v1.md` | ✅ 现役 | 性能降级方案 |

---

## 📝 治理建议

1. **定期同步**：每当L1层文档发生重大变更（如SSOT更新），必须立即检查L2层文案的标题和ID引用。
2. **废弃标记**：对于不再使用的旧版本文档，必须在文件名中添加 `.DEPRECATED` 后缀，并在文件头部注明替代文档。
3. **单一真理源**：任何关于“权限”、“进度”、“反馈”的定义，必须以RTB Bible和SYS Feedback Templates为准，禁止在文案文件中自行发明系统术语。
