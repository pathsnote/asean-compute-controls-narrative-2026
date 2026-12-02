#!/usr/bin/env python3
"""
Capability Upgrade #2 + Phase 2 Quantitative Framing & Trilateral Mismatch Pipeline
Single-source-of-truth (SSOT) reproducible computation for:
东南亚算力封堵背景下的中国与企业战略传播叙事 (Pathsnote, 2026-12-02)

Inputs (all from 数据与资料/):
  - 01_三方语料与一级事实证据库.csv
  - 02_标杆企业2026Q4算力合规叙事对标表.csv
  - 汇总_P1国内公共议程年度演化.csv
  - 汇总_P5中美与东盟四国电力底数_2024.csv
  - 汇总_P5代表性国产模型算力参数_EpochAI.csv
  - nas_p2_新加坡BIS实体清单.csv / nas_p2_马来西亚BIS实体清单.csv

Outputs (to 数据与资料/):
  - 分析输出_01_三方框架与安全化对比矩阵.csv
  - 分析输出_02_中东盟美三端话术接受度分差矩阵.csv
  - 分析输出_03_ABP承重假设与90天监测触发器台账.csv
  - 分析输出_核心统计校验摘要.json
"""
import json
import os
import pandas as pd

from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent
BASE_DATA = str(ROOT_DIR / "data")
OUT_DATA = str(ROOT_DIR / "outputs")
os.makedirs(OUT_DATA, exist_ok=True)


def load_unique_bis(fname: str) -> int:
    df = pd.read_csv(os.path.join(BASE_DATA, fname))
    names = set()
    for s in df["匹配字段JSON摘要"]:
        try:
            d = json.loads(s)
            nm = str(d.get("name", "")).strip().upper()
            if nm:
                names.add(nm)
        except Exception:
            pass
    return len(names)


def main():
    corpus = pd.read_csv(os.path.join(BASE_DATA, "01_trilateral_corpus_n34.csv"))
    enterprises = pd.read_csv(os.path.join(BASE_DATA, "02_benchmark_firms_2026q4.csv"))
    p1 = pd.read_csv(os.path.join(BASE_DATA, "04_cn_domestic_agenda_annual_panel.csv"))
    energy = pd.read_csv(os.path.join(BASE_DATA, "05_electricity_2024_us_cn_asean4_owid.csv"))
    epoch = pd.read_csv(os.path.join(BASE_DATA, "06_chinese_models_epochai_slice.csv"))

    # --- Assertion 1: Zero nulls in critical corpus columns ---
    required_cols = ["doc_id", "camp", "actor", "evidence_grade", "primary_frame", "securitization_0_3"]
    assert corpus[required_cols].notna().all().all(), "Null values found in core corpus columns!"
    assert set(corpus["evidence_grade"].unique()).issubset({"E1", "E2", "E3"}), "Invalid evidence grade!"

    # --- Table 1: Three-Camp (+ Enterprise) Framing & Securitization Matrix ---
    camp_rows = []
    for camp, grp in corpus.groupby("camp"):
        top_frames = grp["primary_frame"].value_counts().head(3)
        top_frame_str = "; ".join(f"{k} ({v})" for k, v in top_frames.items())
        e1_share = round((grp["evidence_grade"] == "E1").mean() * 100, 1)
        mean_sec = round(grp["securitization_0_3"].mean(), 2)
        high_sec_pct = round((grp["securitization_0_3"] >= 2).mean() * 100, 1)
        dom_axis = grp["compliance_vs_sovereignty"].value_counts().index[0]
        camp_rows.append({
            "camp": camp,
            "n_docs": int(len(grp)),
            "e1_primary_pct": e1_share,
            "mean_securitization_0_3": mean_sec,
            "high_securitization_pct": high_sec_pct,
            "dominant_posture": dom_axis,
            "top_primary_frames": top_frame_str,
        })
    df_camp = pd.DataFrame(camp_rows).sort_values("mean_securitization_0_3", ascending=False)
    df_camp.to_csv(os.path.join(OUT_DATA, "01_camp_framing_securitization_matrix.csv"), index=False)

    # --- Table 2: Trilateral Narrative Mismatch Matrix (China Domestic vs ASEAN Hub vs US Regulatory) ---
    # Note: Explicitly tagged as Analytical Calibration Rubric (E3) grounded in corpus E1/E2 evidence
    trilateral_data = [
        {
            "expr_id": "EXPR-01",
            "category": "高危反噬型 (High-Risk Backfire)",
            "level": "Enterprise",
            "expression_type_zh": "宣称借助东南亚/新加坡/马来西亚节点「曲线获取算力/突破封锁」",
            "expression_type_en": "Tout SEA/Singapore/Malaysia hubs as 'backdoors to bypass chip bans'",
            "cn_domestic_score": 78,
            "asean_hub_score": 12,
            "us_regulatory_score": 8,
            "gap_cn_to_asean": -66,
            "gap_cn_to_us": -70,
            "grounding_docs": "US-03;US-04;AS-02;ENT-10",
            "evidence_type": "E3_Analytical_Rubric_Grounded_in_E1"
        },
        {
            "expr_id": "EXPR-02",
            "category": "高危反噬型 (High-Risk Backfire)",
            "level": "Enterprise",
            "expression_type_zh": "国产芯片/模型「单卡吊打英伟达」「彻底粉碎封锁」情绪爽文",
            "expression_type_en": "Nationalist triumphalism ('single-chip surpasses NVIDIA / crushes ban')",
            "cn_domestic_score": 86,
            "asean_hub_score": 28,
            "us_regulatory_score": 16,
            "gap_cn_to_asean": -58,
            "gap_cn_to_us": -70,
            "grounding_docs": "CN-06;ENT-07",
            "evidence_type": "E3_Analytical_Rubric_Grounded_in_E1"
        },
        {
            "expr_id": "EXPR-03",
            "category": "单边损耗型 (Defensive Friction)",
            "level": "State",
            "expression_type_zh": "纯防御性控诉「美方经济胁迫/长臂管辖，必将采取必要反制」",
            "expression_type_en": "Pure reactive protest ('U.S. economic coercion; resolute countermeasures')",
            "cn_domestic_score": 84,
            "asean_hub_score": 38,
            "us_regulatory_score": 15,
            "gap_cn_to_asean": -46,
            "gap_cn_to_us": -69,
            "grounding_docs": "CN-01;CN-03;AS-02;AS-04",
            "evidence_type": "E3_Analytical_Rubric_Grounded_in_E1"
        },
        {
            "expr_id": "EXPR-04",
            "category": "单边损耗型 (Defensive Friction)",
            "level": "Enterprise",
            "expression_type_zh": "强调与本国国家级项目/补贴深度绑定及创始人高度集权",
            "expression_type_en": "Emphasize state-backed national champion status & founder centralization",
            "cn_domestic_score": 82,
            "asean_hub_score": 34,
            "us_regulatory_score": 14,
            "gap_cn_to_asean": -48,
            "gap_cn_to_us": -68,
            "grounding_docs": "US-03;US-06;ENT-01;ENT-05",
            "evidence_type": "E3_Analytical_Rubric_Grounded_in_E1"
        },
        {
            "expr_id": "EXPR-05",
            "category": "东盟共鸣型 (ASEAN Bridge Frame)",
            "level": "State",
            "expression_type_zh": "聚焦「单边远程算力许可冻结第三国数字基建与主权发展权」",
            "expression_type_en": "Highlight collateral freeze on third-country digital FDI & sovereign AI rights",
            "cn_domestic_score": 72,
            "asean_hub_score": 82,
            "us_regulatory_score": 44,
            "gap_cn_to_asean": 10,
            "gap_cn_to_us": -28,
            "grounding_docs": "AS-03;AS-05;AS-06;AS-07;US-09",
            "evidence_type": "E3_Analytical_Rubric_Grounded_in_E1"
        },
        {
            "expr_id": "EXPR-06",
            "category": "全球公域型 (Global Commons Frame)",
            "level": "State & Enterprise",
            "expression_type_zh": "以「开源开放权重 + 低算力高效架构 + 可复现评测」定义数字公共品",
            "expression_type_en": "Frame open-weight models & compute-efficient engineering as digital public goods",
            "cn_domestic_score": 78,
            "asean_hub_score": 86,
            "us_regulatory_score": 68,
            "gap_cn_to_asean": 8,
            "gap_cn_to_us": -10,
            "grounding_docs": "ENT-06;CN-05;US-09",
            "evidence_type": "E3_Analytical_Rubric_Grounded_in_E1"
        },
        {
            "expr_id": "EXPR-07",
            "category": "高信誉合规型 (Institutional Trust)",
            "level": "Enterprise",
            "expression_type_zh": "坦诚披露训练节奏受限与推理不受影响，明确资本开支与国产替代时间表",
            "expression_type_en": "Candidly split training vs inference impact with disciplined capex disclosure",
            "cn_domestic_score": 64,
            "asean_hub_score": 79,
            "us_regulatory_score": 82,
            "gap_cn_to_asean": 15,
            "gap_cn_to_us": 18,
            "grounding_docs": "ENT-02;ENT-03;US-05",
            "evidence_type": "E3_Analytical_Rubric_Grounded_in_E1"
        },
        {
            "expr_id": "EXPR-08",
            "category": "高信誉合规型 (Institutional Trust)",
            "level": "Enterprise",
            "expression_type_zh": "证明实体物理/逻辑隔离、独立合规官(CCO)/董事会治理与第三方可审计",
            "expression_type_en": "Demonstrate ring-fenced governance, independent CCO & third-party KYC audit",
            "cn_domestic_score": 42,
            "asean_hub_score": 88,
            "us_regulatory_score": 85,
            "gap_cn_to_asean": 46,
            "gap_cn_to_us": 43,
            "grounding_docs": "ENT-01;ENT-05;AS-02;AS-04",
            "evidence_type": "E3_Analytical_Rubric_Grounded_in_E1"
        },
    ]
    df_tri = pd.DataFrame(trilateral_data)
    # Mechanical assertion: verify gap arithmetic
    assert (df_tri["gap_cn_to_asean"] == df_tri["asean_hub_score"] - df_tri["cn_domestic_score"]).all()
    assert (df_tri["gap_cn_to_us"] == df_tri["us_regulatory_score"] - df_tri["cn_domestic_score"]).all()
    df_tri.to_csv(os.path.join(OUT_DATA, "02_trilateral_expression_mismatch_matrix.csv"), index=False)

    # --- Table 3: ABP Load-Bearing Assumptions & 90-Day Tripwires Ledger ---
    abp_rows = [
        {
            "assumption_id": "ABP-01",
            "scope": "国家战略传播 (State)",
            "load_bearing_assumption": "东盟枢纽国（新/马/泰/印）虽公开执行美方BIS合规，但在商业与基础设施层面仍不愿接受「美国母公司垄断区域AI算力」，存在「数字发展权」叙事共鸣空间。",
            "importance": "High (承重)",
            "vulnerability": "Medium-High (脆弱)",
            "leading_signal": "新/马官方是否与美方达成双边「可信实体白名单」并将非美云商彻底排除；ISEAS/The Edge评论对中资开源生态态度。",
            "milestone_window": "2026-12 至 2027-02 (90天整改期)",
            "shaping_action": "官方与智库同步用「东盟数据中心投资冻结+开源公共品」替代纯反美抗议；推动东盟本地高校/企业接入开放权重模型。",
            "hedging_action": "若新/马全面倒向美方双边白名单，国家传播重心立即向中东、拉美、东盟二线国及「国内绿电算力+物理AI」优势切换。",
            "decision_trigger": "2027-01-19 BIS评议截止前后，若新加坡与马来西亚同时宣布仅向美系/白名单主体发放大规模AI芯片进口配额，即触发策略切换。",
            "monitoring_status": "NOT_CONFIGURED (PLAN_REVIEW)"
        },
        {
            "assumption_id": "ABP-02",
            "scope": "国家与企业 (State & Enterprise)",
            "load_bearing_assumption": "BIS 2026-23529 保留的「商业推荐系统豁免」与「未管制开源模型权重」在 2027年1月新一届民主党国会履职后不会被迅速收紧封死。",
            "importance": "High (承重)",
            "vulnerability": "High (高度脆弱)",
            "leading_signal": "2026-12-07 COINS评议汇总、2027-01-10 商务部关联方暂停到期动向、2027-01-19 BIS 2026-23529 评议中鹰派议员/智库是否要求删去推荐系统豁免或纳入开源权重。",
            "milestone_window": "2026-12-07 至 2027-03-15",
            "shaping_action": "中国企业及海外合规法务团队通过匿名/行业协会渠道论证商业推荐与开源权重属全球基础软件生态，不构成SI安全威胁。",
            "hedging_action": "企业对外不再以「永远受豁免」作融资或客户承诺，提前准备应用层本地推理与多云替换预案。",
            "decision_trigger": "若美国国会两院新委员会在2027Q1提出修正案收紧商业推荐豁免或开源权重，立即激活企业「完全物理隔离」危机口径。",
            "monitoring_status": "NOT_CONFIGURED (PLAN_REVIEW)"
        },
        {
            "assumption_id": "ABP-03",
            "scope": "企业战略传播 (Type A/C)",
            "load_bearing_assumption": "2027年上半年国产算力（昇腾超节点、平头哥真武等）配合稀疏MoE/开源优化（DeepSeek-Ascend），能够稳定承接国内70%以上推理及阶段性回流训练，不发生大规模宕机或性能塌方丑闻。",
            "importance": "High (承重)",
            "vulnerability": "Medium-High (脆弱)",
            "leading_signal": "国内主流大模型限流/算力不足热搜频次（P1基准监测）、头部云厂2027Q1财报电话会对国产卡良率与训练进度的表述变化。",
            "milestone_window": "2027-02-17 (90天大限) 至 2027-06",
            "shaping_action": "国产芯片与云厂主动去情绪化，以「推理成本+系统可用性+行业落地案例」建立现实预期，严禁「单卡超越」式过度承诺。",
            "hedging_action": "提前建立「训练慢半拍但应用与成本领先」的二线防御叙事，避免一旦模型跑分短期落后欧美即引发全网信任反噬。",
            "decision_trigger": "若2027Q1出现2家以上头部大模型因回流算力不足公开推迟旗舰版本发布，立即切换至「工程效率与场景交付优先」沟通剧本。",
            "monitoring_status": "NOT_CONFIGURED (PLAN_REVIEW)"
        },
        {
            "assumption_id": "ABP-04",
            "scope": "企业战略传播 (Type B IDC)",
            "load_bearing_assumption": "跨国银行与东南亚东道国监管机构认可「法律实体剥离 + 独立CCO + 第三方KYC审计」的合规隔离方案，不会因历史中资背景实施一刀切抽贷。",
            "importance": "High (承重)",
            "vulnerability": "High (脆弱)",
            "leading_signal": "柔佛州/新加坡大型IDC项目银团贷款审批动态（The Edge / Fitch）、美方是否公布首例针对第三国IDC的BIS执法或实体清单案例。",
            "milestone_window": "2026-12 至 2027-03",
            "shaping_action": "Type B企业参照NVIDIA治理范式，主动公开独立合规治理架构、多国客户占比及非政治化的本地电力/就业贡献。",
            "hedging_action": "做好「国内业务与海外平台彻底品牌与资本双轨切割」预案，防止母公司舆情向海外主体交叉传染。",
            "decision_trigger": "若美方在90天整改期内点名任何一家东南亚头部中资背景IDC列入UVL/EL，同类企业须在24小时内发布第三方审计隔离声明。",
            "monitoring_status": "NOT_CONFIGURED (PLAN_REVIEW)"
        },
        {
            "assumption_id": "ABP-05",
            "scope": "中英文母题分发 (Pathsnote)",
            "load_bearing_assumption": "英文政商/智库与跨国高管圈层接受 Pathsnote 以独立研究机构立场发布的「中美东盟三方利益权衡」分析，不会将其简单归类为中方宣传。",
            "importance": "Medium-High (承重)",
            "vulnerability": "Medium (脆弱)",
            "leading_signal": "英文首波发布在 LinkedIn / X 上的机构转发来源（新加坡/欧美分析师、法务、投行占比）及评论语态。",
            "milestone_window": "2026-12 首发后 14 天",
            "shaping_action": "英文版严格执行《Pathsnote English Institutional Register》，优先引用BIS原文、新马部长原话、腾讯/阿里财报原文与OWID/EpochAI公开数据。",
            "hedging_action": "保持中英文母本核心判断一致但切入框架独立重构，不把中文政策建议段机械直译进英文商业受众版本。",
            "decision_trigger": "若英文首波内容被评论区质疑立场单一，立即在后续增补「美企合规成本与东盟银行风控视角」独立数据切片。",
            "monitoring_status": "NOT_CONFIGURED (PLAN_REVIEW)"
        },
    ]
    df_abp = pd.DataFrame(abp_rows)
    df_abp.to_csv(os.path.join(OUT_DATA, "03_abp_assumptions_90day_tripwires.csv"), index=False)

    # --- Quantitative Structural Metrics for SSOT JSON ---
    energy["electricity_generation_twh"] = pd.to_numeric(energy["electricity_generation_twh"], errors="coerce")
    energy["low_carbon_electricity_twh"] = pd.to_numeric(energy["low_carbon_electricity_twh"], errors="coerce")
    energy["renewables_electricity_twh"] = pd.to_numeric(energy["renewables_electricity_twh"], errors="coerce")
    cn_gen = float(energy.loc[energy["country"] == "China", "electricity_generation_twh"].iloc[0])
    cn_low = float(energy.loc[energy["country"] == "China", "low_carbon_electricity_twh"].iloc[0])
    cn_ren = float(energy.loc[energy["country"] == "China", "renewables_electricity_twh"].iloc[0])
    us_gen = float(energy.loc[energy["country"] == "United States", "electricity_generation_twh"].iloc[0])
    asean4 = energy[energy["country"].isin(["Singapore", "Malaysia", "Thailand", "Indonesia"])]
    asean4_gen = round(float(asean4["electricity_generation_twh"].sum()), 2)
    asean4_low = round(float(asean4["low_carbon_electricity_twh"].sum()), 2)

    p1_compute = p1[p1["keyword"] == "算力"].set_index("year")["hits"].to_dict()
    sg_bis_unique = load_unique_bis("07_opensanctions_bis_el_singapore.csv")
    my_bis_unique = load_unique_bis("08_opensanctions_bis_el_malaysia.csv")

    summary = {
        "as_of_date": "2026-12-02",
        "corpus_total_docs": int(len(corpus)),
        "corpus_e1_count": int((corpus["evidence_grade"] == "E1").sum()),
        "corpus_e2_count": int((corpus["evidence_grade"] == "E2").sum()),
        "enterprises_benchmarked": int(len(enterprises)),
        "camp_securitization_means": {
            r["camp"]: r["mean_securitization_0_3"] for _, r in df_camp.iterrows()
        },
        "trilateral_backfire_avg_gap_cn_to_asean": round(
            float(df_tri[df_tri["category"].str.startswith("高危")]["gap_cn_to_asean"].mean()), 1
        ),
        "trilateral_backfire_avg_gap_cn_to_us": round(
            float(df_tri[df_tri["category"].str.startswith("高危")]["gap_cn_to_us"].mean()), 1
        ),
        "trilateral_trust_avg_gain_cn_to_asean": round(
            float(df_tri[df_tri["category"].str.startswith("高信誉")]["gap_cn_to_asean"].mean()), 1
        ),
        "owid_2024_electricity_twh": {
            "china_total": round(cn_gen, 2),
            "china_low_carbon": round(cn_low, 2),
            "china_renewables": round(cn_ren, 2),
            "us_total": round(us_gen, 2),
            "asean4_total": asean4_gen,
            "asean4_low_carbon": asean4_low,
            "china_to_asean4_ratio": round(cn_gen / asean4_gen, 2),
            "china_renewables_to_asean4_total_ratio": round(cn_ren / asean4_gen, 2),
        },
        "p1_compute_hotsearch_by_year": {str(k): int(v) for k, v in p1_compute.items()},
        "p1_compute_growth_2021_to_2026_x": round(p1_compute.get(2026, 0) / max(p1_compute.get(2021, 1), 1), 1),
        "p2_unique_bis_el_entities": {
            "singapore_slice": sg_bis_unique,
            "malaysia_slice": my_bis_unique,
        },
        "epochai_notable_counts_in_slice": epoch["family"].value_counts().to_dict(),
    }

    with open(os.path.join(OUT_DATA, "summary_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print("=== PIPELINE ASSERTIONS PASSED ===")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("\n--- TABLE 1: CAMP FRAMING & SECURITIZATION ---")
    print(df_camp.to_string(index=False))
    print("\n--- TABLE 2: TRILATERAL EXPRESSION MISMATCH ---")
    print(df_tri[["expr_id", "level", "cn_domestic_score", "asean_hub_score", "us_regulatory_score", "gap_cn_to_asean", "gap_cn_to_us"]].to_string(index=False))


if __name__ == "__main__":
    main()
