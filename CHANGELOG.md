# Changelog

## 1.5.54 — 2026-12-06

- references/04: §7 adds rule “新公式按‘定义—代入—中间步骤—结果’四段写” — do not jump from a defining equation to the final expression. Give the defining likelihood/density/estimator, state which earlier equation is substituted, keep key intermediate lines (log, rearrangement, first-order condition, discriminant, Vieta), and number only the final result. One multi-line block; intermediate lines unnumbered. §10 adds a checklist item.
- SKILL.md: version 1.5.54; summary line, 公式与推导 bullet and quality gate extended.
- Trigger equation: the conditional QMLE likelihood in course_paper_template.tex, rewritten as one align with L, log-likelihood, variance substitution, and final expression.
- zh edition only; en edition sync pending.

## 1.5.53 — 2026-12-06

- references/04: §7 adds rule “数学元组、参数组、向量等指代必须带表达式” — write “可识别的四元组 $(f_0,\kappa,A,\sigma_\xi^2)$”, not “可识别的四元组”. A tuple label states the type but not its members; when the same paragraph contains another four-tuple $(\kappa,\sigma_\chi,\sigma_\xi,\rho)$, the bare label is ambiguous. Restate the expression when the reference starts a new paragraph, shifts the argument, or serves as the sentence subject. §10 adds a checklist item.
- SKILL.md: version 1.5.53; summary line and 语病 quality gate extended.
- Trigger sentence: “可识别的四元组可由两条互补路径估计。”
- zh edition only; en edition sync pending.

## 1.5.52 — 2026-12-06

- references/04: §7 句式禁忌扩展到“不是……只是……”“并非……只不过……”；凡先否定再肯定的对举都按否定对举处理，改为正面陈述或拆句。触发句：“这不是识别假设，只是报告基准的选择。”
- references/09: 禁用词表补“不是……只是”“并非……只不过”；§3.1 替换表补“让 X 取下限”这类口语使令动词，改为“使 X 取下限”。
- SKILL.md: version 1.5.52；语体禁令、摘要句与语病质量门同步补入该变体。
- zh edition only; en edition sync pending.

## 1.5.51 — 2026-12-06

- references/04: §7 adds rule “数学推导的中间式要逐式标出来源” — for inversion, discriminant, Vieta, and quadratic-formula steps, state which prior equation is multiplied/moved/substituted and why a root is chosen; do not jump from a definition to a root formula or feasibility condition. §10 adds a checklist item.
- SKILL.md: version 1.5.51; summary line and 公式与推导 quality gate extended.
- zh edition only; en edition sync pending.

## 1.5.50 — 2026-12-06

- references/04: §7 adds rule “正反对照要用显性转折词” — when a sentence states what the model determines and the next states what the data cannot identify, or a claim holds and then fails, use 然而/但/不过; mere juxtaposition reads as an addendum, not a limitation. §10 adds a checklist item.
- references/09: §3.3 question 9 extended with the same contrast-marker check.
- SKILL.md: version 1.5.50; summary line and 语病 quality gate extended.
- zh edition only; en edition sync pending.

## 1.5.49 — 2026-12-05

- references/09: §3.3 adds question 17 — repeated “设” in consecutive definitions reads as a checklist and hides whether each item is observed data, a modeling assumption, or a derived probability. Use “记 X 为……” for observed counts, “假定……” for assumptions, “给定……时” for conditional distributions. Merge nested counts such as $n_t$ and $K_t$ into one sentence with “其中”. “并设” cannot join two assumptions across sentence boundaries.
- references/04: new §7 rule “连续定义不要重复同一个‘设’” with the SkyPilot/new-cloud example and a checklist item; §10 checklist extended.
- SKILL.md: version 1.5.49; summary line, 语病 bullet and 语病 checklist extended.
- zh edition only; en edition sync pending.

## 1.5.48 — 2026-12-05

- references/09: §3.3 adds questions 13–16 — whether the grammatical subject can perform the action (time points, dates, catalogs, snapshots cannot be agents), whether an abstract term is named before its mechanism is explained, whether a data-source sentence states the observation date convention, and whether one sentence carries only one piece of information.
- references/04: new §7 rule “绕口先查主语、术语与口径” with three checks and the SkyPilot example; §10 adds a checklist item. The revised thesis sentence now reads: data reconstructed from version-repository snapshots, observation date is the snapshot commit time, catch-up writes all missed changes into one snapshot, changes look same-day but actually occurred on different dates, check commit_time before counting same-day events.
- SKILL.md: version 1.5.48; summary line, 语病 bullet and 语病 checklist extended.
- zh edition only; en edition sync pending.

## 1.5.47 — 2026-12-05

- references/09: §3.3 adds checks 9–12 — sentence-to-sentence relation (causal/contrast/elaboration/qualification/example), a bridge at every argument shift (data cleaning to estimation to pricing, whole to part), one argument center per paragraph, and argument order (fact, reason, operation, conclusion; or target, obstacle, construction, result). Triggered by the thesis paragraph on the second estimation layer: it moved from data cleaning to within-supplier synchronization without a bridge, inserted single-configuration pricing and median-jump implications between $\mu_i$ and the separation of $\lambda_0,p$, then returned to estimation.
- references/04: new §7 rules “句间要有可命名的关系，论述转换要有桥” and “一段只推进一个论述中心”; §10 adds three checklist items. The paragraph now splits into three: supplier-level clock, new-cloud separation, pricing implications; transitions are “剔除伪同步后”“因此”“新型云的调价发生在配置层面”“在定价上”“不过”.
- SKILL.md: version 1.5.47; summary line and 语病 bullet extended; new checklist item **衔接**.
- zh edition only; en edition sync pending.

## 1.5.46 — 2026-12-05

- references/09: new §3.3 rule 8 “由 A 转为 B / 从 A 到 B 两端同类吗” — the two sides must have the same phrase type (both verb phrases, both noun phrases, or both adjectives); do not compress away the predicate and leave an adjective against a noun phrase. Triggered by “RunPod 与 Shadeform 由零星转为每日多区域”: “零星” is an adjective and cannot stand for an event, while “每日多区域” is frequency plus place; the original correct sentence was “由零星出现转为每日覆盖多个区域”. Rule added to §3.3 逐句语病检查 and §6 checklist; “六问” corrected to “以下各问”; SKILL.md summary extended. check_note.py cannot catch this; manual pass required.
- zh edition only; en edition sync pending.

## 1.5.45 — 2026-12-05

- references/04: new rule “数学项不用空间动词‘进入’” — when the object is a residual, coefficient, integral or other mathematical term, do not write “进入” (the term is not a container); use “计入/并入/归入” for composition, “等于” for equality, “定义为” for definition. Added to §7 中文笔记文风 after the spoken-verb rule and to §10 交付前快速检查; SKILL.md summary line extended. Triggered by “差额还含 ...，进入 $\delta_{ijt}$”: $\delta_{ijt}$ is a mismatch term, not a space; the thesis now reads “这一项计入 $\delta_{ijt}$”. check_note.py cannot catch this; manual pass required.
- zh edition only; en edition sync pending.

## 1.5.43 — 2026-12-05

- references/04: new rule “估计或操作前先说明要估计什么、下一步做什么” — before estimation, normalization, substitution, transformation or averaging, state which parameter or quantity the step determines, why the step is needed, and where it lands. Do not normalize first and only several sentences later say “接下来估计……”; readers then cannot tell whether “固定 N 的平均水平为零” is estimating $c_{\mathrm N}$ or choosing a benchmark. Added to §7 中文笔记文风 after the small-conclusion rule and to §10 交付前快速检查; SKILL.md summary line extended. Triggered by a thesis paragraph that fixed the N benchmark before stating that the next step estimates $c_{\mathrm H}$ and $c_{\mathrm{sp}}$; the paragraph now opens with the estimation target and says the estimate has two steps, benchmark first, paired difference second.
- zh edition only; en edition sync pending.

## 1.5.42 — 2026-12-05

- references/04: new rule “小结论也要给出证明或来源” — invariance, cancellation and identification claims (“对任意常数……不变”“可消去”“只识别……”“等价于”) need a minimal derivation or a pointer to an earlier proved formula, not a bare assertion. Added to §7 中文笔记文风 after the definition rule and to §10 交付前快速检查; SKILL.md summary line extended to “小结论须给最小推导或前文出处”. Triggered by a thesis sentence claiming $(\ln V_t+k,c_X-k)$ leaves the observed quote unchanged: the earlier text only said the level benchmark had to be unified, it did not prove the shift invariance. The thesis now expands the H case $(\ln V_t,c_{\mathrm H})\to(\ln V_t+k,c_{\mathrm H}-k)$ and states that the other three categories follow by the same argument.
- zh edition only; en edition sync pending.

## 1.5.41 — 2026-12-05

- references/04: new rule “定义或构造量前先交代目标与识别障碍” — before introducing a new symbol, paired difference, or estimator, state what is being estimated, why the raw data cannot identify it, and what the construction cancels; only then give the definition. Added to §7 中文笔记文风 before “不写宣告式元话语” and to §10 交付前快速检查; SKILL.md summary line extended. Triggered by a thesis paragraph that defined $\Delta^X_{ijt}$ and $\hat c_X$ without first saying the estimation target was $c_{\mathrm H}$/$c_{\mathrm{sp}}$ and that same-day same-model pairing cancels $\ln V_t$. Logic order: target → identification obstacle → construction → estimator → bias source.
- zh edition only; en edition sync pending.

## 1.5.40 — 2026-12-05

- references/04: new rule “方法句要写出操作与反事实” — identification/estimation sentences of the form “按 X 对齐可避免 Y” must state what the operation cancels, what goes wrong without it, and one concrete example; a compressed conclusion is not an explanation. Added to §7 中文笔记文风 after “概括句要拆出机制” and to §10 交付前快速检查; SKILL.md summary line now reads “概括句与识别/估计方法句须拆出机制与反事实”. Triggered by a thesis sentence (“按日期与型号对齐可避免第 3.2 节所示的样本构成跳变混入截距”) that readers could not decode.
- zh edition only; en edition sync pending.

## 1.5.39 — 2026-11-22

- New rule “研究启示部分的标题统一写研究启示”: the section connecting the paper to the reader's own research is always headed “研究启示”, never “与本人研究的关系 / 与我的研究的关系 / 对我研究的启示”. Added to `SKILL.md` (铁律 4 + explicit rule), `references/04` §6 禁用表达表, and `check_note.py` (STYLE warning on such headings). Renamed the heading in `templates/synthesis.md` and the example blurb in `examples/vaswani2017-attention.md`. Rationale: notes are public and must not expose the reader's own research direction; a neutral heading avoids first-person framing. Note: the L2 note template's §7.5 remains “信息缺口”; “研究启示” is a separate section, not a rename of §7.5.
- zh edition only; en edition sync pending.

## 1.5.38 — 2026-11-22

- New rule “补充内容标注用（补充）不用（我补充）”: headings that flag note-author additions write “（补充）”, e.g. “7.2 进一步的局限（补充）”; the first-person phrasing 我补充 / （我补充）/ 我补充： is disallowed anywhere in the note. Added to `SKILL.md`, `references/04` §6 禁用表达表, and `check_note.py` (STYLE warning on “我补充”). Renamed the 7.2 heading to “（补充）” in `references/02`, `templates/note-L2.md`, `templates/note-L2-system.md`, `examples/vaswani2017-attention.md`, `docs/wechat-article.md`, and updated `.github/translation-glossary.md` and the sample text in `docs/make_figures.py`. Rationale: notes are objective summaries; first person breaks the paper-style register.
- zh edition only; en edition sync pending.

## 1.5.37 — 2026-11-21

- `SKILL.md`, `references/01`, `references/04`, `templates/note-L2.md`: new rule “模糊评价要具体化” — vague verdicts like 估计不稳/结果不稳/直接平均不稳 must name the checkable cause: few observations, heavy overlap among them shrinking the effective sample, large variance or standard error, sensitivity to the start date or individual observations. Give sample counts or the size of the change when available. Added to the 禁用表达与替换 table in `references/04` §6.
- zh edition only; en edition sync pending.

## 1.5.36 — 2026-11-20

- `SKILL.md`, `references/01`, `references/04`, `templates/note-L2.md`: new rule “并列对举补全及物动词的宾语” — 含/不含, 有/没有, 包括/不包括, 适用于/不适用于, 等于/不等于 are transitive and need a nominal object. In “A 含 X，B 不含”, the object of 不含 must be supplied (“B 不含 X” or “B 不含这一项”), not left to be recovered from the first clause. Example: “合成价含容量锁定溢价，真实期货价不含” → “合成价含容量锁定溢价，真实期货价不含这一溢价”. A special case of question ① of the 句子完整性七问.
- zh edition only; en edition sync pending.

## 1.5.35 — 2026-11-19

- `SKILL.md`, `references/01`, `references/04`, `templates/note-L2.md`: new rule “一个成分不兼作宾语与主语” — verbs like 用到/应用/采用/借助 take a nominal object, not a proposition such as “某式对某对象成立”. A sentence like “推导用到 Eq. (4) 对两个费率函数分别成立” makes Eq. (4) serve as both the object of 用到 and the subject of 成立; split it and give the second predicate its own subject (“这一步两次用到 Eq. (4)。该式对两个费率函数分别成立”).
- zh edition only; en edition sync pending.

## 1.5.34 — 2026-11-19

- `SKILL.md`, `references/01`, `references/04`, `templates/note-L2.md`: clarify the “推导不跳步” boundary — taking the limit of a difference quotient to obtain a derivative is a standard operation like moving terms or combining like terms. Write the difference quotient, then write “取 $\Delta\to 0$ 极限，得” and go straight to the target formula; do not spell out the geometric meaning of numerator/denominator or explain how the average slope tends to the derivative.
- zh edition only; en edition sync pending.

## 1.5.33 — 2026-11-11

- `references/04`: new rule “附录推导要为目的服务” — a definition appendix carries the definition, how to read it, when it holds, its range and truncation; special-case expansions (e.g. least-squares orthogonality) collapse into one conclusion sentence unless they change how the number is read.
- `references/09`: 3.1 gains the row for over-expanded derivations under a definition.
- zh edition only; en edition sync pending.

## 1.5.32 — 2026-11-11

- `references/04`: new rule “定义式与推导式要分清” — definitions, conventions and scoring rules must not be pointed to as “推导见附录”; use “定义与性质见…”, “定义与归一化理由见…”, and name appendix sections accordingly. The body states “这是定义，不由其他式子推出”.
- `references/09`: 3.1 gains the row for “Eq. (x) 的推导见附录”.
- zh edition only; en edition sync pending.

## 1.5.31 — 2026-11-11

- The single-paper note no longer has a “研究空白与可追问问题” section: it repeated the limitations, failure cases and comparison already written in §5–§7. Unresolved questions now go into §7.2 (further limitations) or §5 (failure cases).
- Section numbering shifts again: L2 ends at 8 关键原文摘录; L3 uses 9 复现计划, 10 公式与推导核查. `SECTIONS`, the GAP check (removed), the L3 REPRO checks, `SKILL.md` structure table/Step 6/quality gate/component table/examples/file index and both L2 templates are updated.
- `references/03`: states that gap analysis belongs to multi-paper synthesis, not to single-paper notes.
- Both L2 templates now end with §8 关键原文摘录; `templates/reproduction-plan.md` renumbered to §9 复现计划 / §10 公式与推导核查.
- zh edition only; en edition sync pending.

## 1.5.30 — 2026-11-11

- Reading notes no longer contain a “与我的研究的关系 / 启发” section: notes are public and must not expose the reader's own research direction or background.
- Section numbering shifts: L2 is now 8 研究空白, 9 关键原文摘录; L3 adds 10 复现计划, 11 公式与推导核查. Updated in `SECTIONS`, the GAP check (now §8), L3 REPRO checks (§10/§11), `SKILL.md` structure table, Step 6, quality gate, component table, examples and file index.
- `references/04`: the example that pointed to “第 8 节” no longer does.
- `templates/note-L2.md` / `note-L2-system.md`: §8 block removed and §9 renumbered.
- zh edition only; en edition sync pending.

## 1.5.29 — 2026-11-11

- Reading notes no longer carry a “信息缺口 / 未核实项” section: unread supplementary material, un-cloned repositories and similar writer-side verification gaps belong in the delivery note, not in the note itself.
- `SKILL.md`: §7.5 removed from the L2/L3 section list and the structure table; the quality-gate item “未获取/未核实的信息已集中列出” becomes “未核实项没有写进笔记正文”.
- `references/04`: unlocatable content is not listed in the note; it goes to the delivery note.
- templates `note-L2.md` / `note-L2-system.md`: §7.5 block removed, §7.4 renamed 有效性与可复现性.
- zh edition only; en edition sync pending.

## 1.5.28 — 2026-11-11

- `references/04`: new rule “方法论借词要给白话” — threats to validity / 效度 / 构念 / 内部有效性 / 外部有效性 need a one-line gloss at first use; headings avoid the bare word 威胁 (“有效性与可复现性”, “影响有效性的因素”).
- `references/09`: 3.1 gains the row for “威胁有效性与可复现性”.
- `check_note.py`: “威胁” joins the packaging-word warnings.
- zh edition only; en edition sync pending.

## 1.5.27 — 2026-11-11

- `references/04`: new rule “补救写成动作加目的” — two actions that solve two different problems are written as two sentences, each stating its purpose, instead of one “…并…，是可行补救” noun judgement.
- `references/09`: 3.1 gains the row for that pattern; delivery checklist gains the corresponding item.
- zh edition only; en edition sync pending.

## 1.5.26 — 2026-11-11

- Length policy changed: the fixed per-type word bands are gone. Notes scale with the paper — frontmatter gains `paper_pages`, and the body is checked against 250–700 characters per page (10 pages ≈ 2.5–7k characters). No fixed cap, no silent compression.
- `check_note.py`: `LENGTH_BAND` replaced by `PAGES_PER_CHAR`; the length check now reads `paper_pages`. New warning when 报告/取 lacks a concrete quantity (“报告首次运行的成绩”, “取 5 次中最优的一次”).
- `SKILL.md`: Step 7 gains an explicit “逐句过七问” pass; the L2 table row and quality gate now state the per-page rule.
- `references/08`: new §2.6 篇幅与原文匹配; checklist item updated.
- `references/04` (7th question, item 1): examples for report/take/give objects.
- zh edition only; en edition sync pending.

## 1.5.25 — 2026-11-11

- `references/04`: new rule “反模板复读” — consecutive items must not share one sentence pattern (six “影响是……验证办法是……” reads like a checklist); each item expands as fact, qualification, testable follow-up, with the subject present.
- `references/09`: new §3.5 “模板化段落” with the six-limitation block as a before/after example.
- `SKILL.md`: quality gate adds the non-repetitive-item-style item.
- zh edition only; en edition sync pending.

## 1.5.24 — 2026-11-11

- `references/04`: new rule “条目标题不用比喻” — section headings and numbered item names must be plain noun phrases (“系统规模有上限” not “规模封顶”; “失败归类依赖人工判断” not “靠人眼”; “样本量偏小” not “样本太少”).
- `references/09`: 3.1 gains the row for the four-character metaphors.
- `check_note.py`: “封顶” and “靠人眼” join the packaging-word warnings.
- zh edition only; en edition sync pending.

## 1.5.23 — 2026-11-11

- `references/04`: new rule “压缩名词写全” — 领域差 / 样本差 must be written out (不同领域之间的差异), and “不了”式 predicates (分辨不了 / 看不出) become 无法分辨 / 无法判断 with the object stated.
- `references/09`: 3.1 gains rows for 领域差, 分辨不了 and the prose-colon habit (split into two sentences unless it is a caption or list lead-in).
- `check_note.py`: adds both phrases to the banned list and warns when prose colons exceed 2.
- zh edition only; en edition sync pending.

## 1.5.22 — 2026-11-11

- `references/04` (7th grammar question) and `references/09` §3.3: a comparison summary must state which asymmetry, whom it favors, and the net difference; “方向相反 / 净差未量化” alone is not enough. Counter-example “两处偏差反向，净差未量化” and its rewrite added.
- zh edition only; en edition sync pending.

## 1.5.21 — 2026-11-11

- `references/04`: new rule “单字动词不用” — 报/做/搞/弄/给 must be written out (报告/执行/处理/给出), and the same verb should not repeat within a paragraph; examples “报 5 次 / 各报一个模型 / 报首次运行” give the rewrites.
- `references/09`: 3.1 gains the row for the three “报” usages.
- `check_note.py`: regex warning for a bare “报” before a number, 首次 or Cohen, and for “各报”.
- zh edition only; en edition sync pending.

## 1.5.20 — 2026-11-11

- `references/04`: new rule “中英不混用” — once the glossary gives a Chinese term, prose uses it (智能体 / 基座模型 / 消融实验); English stays inside formulas, code, quotations and first-mention originals. No “agent 一侧” comparison framing; write “本文报…，对照方法报…”.
- `references/09`: 3.1 gains the row for “agent 一侧取 5 次中最好”.
- `check_note.py`: regex warning for an English word followed by “一侧”.
- zh edition only; en edition sync pending.

## 1.5.19 — 2026-11-11

- `references/04`: new rule “术语不得截断” — 可观测 must not shrink to “可观”, 可解释性 not to “可解释”; check that abbreviations do not change the word’s meaning or part of speech.
- `references/09`: 3.1 gains the row “部分可观 → 部分可观测（partial observability）”.
- `check_note.py`: regex check for “部分可观” without 测.
- zh edition only; en edition sync pending.

## 1.5.18 — 2026-11-11

- `references/09`: 3.4 gains rows for “要打折看 / 打个问号” and “站不住 / 不够看” — colloquial verdicts are replaced by an explicit evidence judgment (“证据较弱，需降低权重，理由见 §x”).
- `references/04`: the colloquial-predicate list and the checklist item now include these four phrases.
- `check_note.py`: four more phrases added to the banned-phrase check.
- zh edition only; en edition sync pending.

## 1.5.17 — 2026-11-11

- `references/04`: new rule “术语译名用标准译法” — check the field’s conventional translation first; backbone for an LLM behind an agent is “基座模型 / 底座模型”, not the literal “骨干模型”; glossary entries carry the source term (“基座模型（LLM backbone）”).
- `references/09`: 3.1 gains the row for “骨干模型 / 换骨干”.
- `check_note.py`: “骨干模型” joins the packaging-word warnings.
- zh edition only; en edition sync pending.

## 1.5.16 — 2026-11-11

- `references/09`: new section 3.4 “口语谓语与俚语：整句重写，不是换词” — 接不上/跟不上/搞不定/没戏/差远了/拿不出手/吃力 are colloquial judgments that must be rewritten as verifiable statements (who, on which task, what result, which evidence).
- `references/04`: new rule “口语谓语整句重写”, with the checklist item; delivery checklist gains “无口语谓语”.
- `check_note.py`: six colloquial predicates added to the banned-phrase check.
- `SKILL.md`: quality gate adds the colloquial-predicate item.
- zh edition only; en edition sync pending.

## 1.5.15 — 2026-11-11

- `references/04`: the sentence-grammar checklist grows from six to seven questions — new item 7 on count–enumeration agreement (“一处” cannot head a two-item list) and on naming the direction/beneficiary of a comparison instead of writing only “方向相反”.
- `references/09`: §3.3 gains the seventh question plus the counter-example “可比性上有一处不对称……两处方向相反，净效应不确定” and its rewrite.
- `SKILL.md`: grammar quality-gate item now names the seven questions.
- zh edition only; en edition sync pending.

## 1.5.14 — 2026-11-11

- `references/04`: new rule “直译动词要落地” — literal “scan” (“扫……的网格”) is rewritten as “把两组的取值逐一组合试跑，共 N 组，取最好的一次”, with a one-line gloss for ML borrowings (grid search, hyperparameter sweep).
- `references/09`: 3.1 gains the row for “扫 α 与阈值的网格”.
- `check_note.py`: regex warning for “扫……网格”.
- zh edition only; en edition sync pending.

## 1.5.13 — 2026-11-11

- `references/04`: new rule “借用术语要落地” — borrowed algorithmic/management metaphors (分治, 抓手, 闭环, 飞轮) must be replaced by plain wording unless the paper itself uses them.
- `references/09`: 3.1 gains a row for “改进重点按领域分治”.
- `check_note.py`: “分治” joins the packaging-word warnings.
- zh edition only; en edition sync pending.

## 1.5.12 — 2026-11-11

- `references/04`: new rule “并列清单用表格” — three or more parallel items belong in a table or line-broken list, not one sentence; English names and Chinese meanings must correspond one-to-one and translations must not add claims absent from the paper.
- `references/09`: 3.1 gains rows for the four-item failure-mode sentence and for the mistranslation “Needed more analysis → 过早收敛”.
- `references/04` checklist gains the corresponding item.
- zh edition only; en edition sync pending.

## 1.5.11 — 2026-11-11

- `references/04`: new rule “括号只放一处补充” — keep the English term in brackets, move definitions into a prose sentence; state count relations explicitly (“各几个” vs “共几个”).
- `references/09`: 3.1 gains rows for the parenthetical-stuffed ablation sentence and the ambiguous “共九个变体”.
- `references/04` checklist gains the corresponding item.
- zh edition only; en edition sync pending.

## 1.5.10 — 2026-11-11

- `references/09`: 3.1 replacement table gains “拆掉 → 去掉/移除” and “幅度随系统变 → 降幅因系统而异”.
- `check_note.py`: “拆掉” joins the banned phrases; “随系统变” joins the suspect-collocation warnings.
- zh edition only; en edition sync pending.

## 1.5.9 — 2026-11-11

- `references/04`: the sentence-grammar checklist grows from five to six questions — new item 6 on verb–object collocation and same-category comparison (“落在……上”, not “落在……” + clause; “场景中的系统不属于……模型”, not “场景不像模型”).
- `references/09`: §3.3 gains the sixth question plus the real counter-example “场任务的风险因此落在场景不像任何已知的物理模型” and its rewrite.
- `SKILL.md`: grammar quality-gate item now names the six questions.
- `check_note.py`: “落在场景 / 落在情况” added to the suspect-grammar warnings.
- zh edition only; en edition sync pending.

## 1.5.8 — 2026-11-11

- `references/04`: new rule “表格标签自足” — row labels and column headers must be readable on their own; generic terms (线性系统 / 任意模型 / 不常见系统) must name the concrete object instead of forcing the reader to look back.
- `references/04` delivery checklist gains the corresponding item.
- zh edition only; en edition sync pending.

## 1.5.7 — 2026-11-10

- `references/04`: new “句子完整性五问” — objects for transitive verbs, subjects in conditional clauses, unambiguous pronouns, non-contradictory modifiers, symmetric parallel clauses; the delivery checklist now requires one sentence-by-sentence pass through the five questions.
- `references/09`: §3.3 rewritten as the five questions with the real bad sentence “正确解存在时它挑得可靠，都不精确正确时…” as a worked counter-example and its rewrite.
- `SKILL.md`: quality gate item for grammar now points to the five questions.
- `check_note.py`: `SUSPECT_GRAMMAR` warning list (e.g. “挑得可靠”, “不精确正确”).
- zh edition only; en edition sync pending.

## 1.5.6 — 2026-11-10

- `references/04`: new rule “口语动词要补对象与环节” — “存不进 / 取不到 / 掉分 / 跑不通” must be rewritten with the interface, object and step ("无法通过 save_result 提交，结果只在外部记忆里").
- `references/09`: 3.1 replacement table gains two rows for these verbs.
- `check_note.py`: “存不进 / 取不到 / 掉分 / 跑不通” added to the banned-phrase check.
- zh edition only; en edition sync pending.

## 1.5.5 — 2026-11-10

- `references/04`: new rule “行话必须补宾语” — elliptical idioms must state what is read off, judged, or checked (“读不出物理” → “看不出包含哪些相互作用”; “不像已知物理” → “不像任何已知的物理模型”).
- `references/09`: 3.1 replacement table gains three rows for “读不出物理 / 不像已知物理 / 物理上不对 / 有物理”.
- `check_note.py`: the four phrases are added to the banned-phrase check.
- zh edition only; en edition sync pending.

## 1.5.4 — 2026-11-10

- `references/04`: new rule for the dagger symbol — † (Hermitian conjugate) must be glossed at first appearance or listed in the symbol table, because readers may lack a quantum-mechanics background; other common algebraic notation (trace, norm, transpose) needs no definition.
- `references/09`: 3.1 gains a row for “去恒等分量” (self-coined; the paper only says "shift").
- `check_note.py`: warns when `\dagger` appears without the phrase 共轭转置; “恒等分量” added to the packaging-word warning list.
- zh edition only; en edition sync pending.

## 1.5.3 — 2026-11-10

- New provenance rule (`references/04`): every `[原文]` claim must be traceable to the paper's own wording; summarizing count phrases and self-coined terms ("七条纪律", "三拍", "原子工具", "闭环") are checked against the source, then rewritten as countable facts ("7 条编号指令，编号 (i)–(vii)") or tagged `[推断]`. Notes must not rename the paper's concepts (system prompt / instructions stay as such).
- `references/09`: 3.1 gains rows for "七条纪律/三拍/四个抓手" and for packaging words (纪律/法则/口诀/心法/原子工具).
- `SKILL.md`: Step 1.5 requires keeping the paper's terminology; Step 7 gains a "回归原文抽查" step (sample 3 `[原文]` claims and re-read the source); quality gate adds traceability and packaging-word items.
- `check_note.py`: `PACKAGING_WORDS` warning list.
- zh edition only; en edition sync pending.

## 1.5.2 — 2026-11-10

- `references/09-humanized-style.md`: new 3.1 telegraphic/colloquial replacement table (处理侧/输入侧/输出侧/分四拍/换回坐标/白拿/零蓝图/都变差/该图为流程示意图等), 3.2 figure descriptions carry no meta-commentary, 3.3 sentence-level grammar self-check; checklist extended.
- `references/04`: figure descriptions must open with “图 N 是流程示意图” and then the reading guide; numbered equations must show their number inside the math (`\tag{n}` or “（n）”); formula groups are laid out per equation, not as a wide multi-column table; sample the paper's own language before writing; read every sentence for subject–predicate–object before delivery.
- `references/08`: system-type `4.3` layout is per-equation blocks; new “二·五” pre-writing language sampling step (3–5 source sentences + 50–100 字 register note); new “四·五” rule for the design-trade-off table's alternative column (mechanism + loss + ablation variant).
- `SKILL.md`: new Step 1.5 language sampling; numbered-equation rule tightened; five new quality-gate items (visible equation numbers, per-equation layout, no meta-commentary in figure descriptions, no telegraphic/colloquial phrases, grammar self-check).
- `check_note.py`: `BANNED_PHRASES` and `\tag` checks (a note citing `Eq. (n)` must show the number inside the formula).
- zh edition only; en edition sync pending.

## 1.5.1 — 2026-11-09

- New `references/09-humanized-style.md`: Chinese "de-AI" punctuation rules derived from the academic-humanizer skill: zero em-dashes, semicolons ≤2 per 1000 characters, colons ≤4 per 1000 and only for lists/captions, sentences ≤50 characters, plus a banned-phrase list and before/after examples.
- `check_note.py`: punctuation-density and AI-phrase checks (errors for notes with `paper_type`, warnings for legacy notes); the long-sentence warning threshold drops from 90 to 60 characters.
- `SKILL.md` / `references/04`: writing rules and the quality gate now include the punctuation layer.
- zh edition only; en edition sync pending.

## 1.5.0 — 2026-11-09

- New archetype layer (`references/08-paper-archetypes.md`): five paper types (theory / system / empirical / dataset / survey), per-type section-4 skeleton, formula & derivation budget, contribution-coverage matrix, and a 7-rule undergraduate readability gate. The skill is now "one core, many archetypes" instead of a formula-only template.
- New template `templates/note-L2-system.md` for system/framework papers: mechanism overview → component & interface table → `4.3 关键机制与形式化` (definitions + "how to read" line, derivations in Appendix 2) → design trade-offs → cost & failure boundary, plus Appendix 2 (key derivations) and Appendix 3 (coverage matrix).
- `check_note.py` is now type-aware: `paper_type` (defaults to theory with a warning), per-type 4.3 checks, coverage-matrix check, readability checks (glossary, "本节将…" transitions, sentences >90 chars), and a per-type body-length estimate. Notes without `paper_type` keep the old behaviour.
- `SKILL.md`: `paper_type` / `audience` frontmatter fields, type-branched step 0 / §4 rules, readability gate, four new quality-gate items, file index. `references/01` and `references/04` cross-reference the archetype layer.
- zh edition only; en edition sync pending.

## 1.4.19 — 2026-11-07

- Added `references/07-self-drawn-figure.md`: ten layout rules for self-drawn schematics, four real defect cases seen in practice (arrow heads landing inside boxes, dangling loop arrows, annotation arrows pointing at whitespace, unbalanced margins / unequal sibling boxes), skeleton code and a pre-delivery checklist.
- Added `scripts/draw_schematic.py`: `Canvas` snaps arrow endpoints to box borders (`edge_point` + pad), asserts no box/arrow/text overlap, equal-size & equal-gap groups, and derives the canvas from the content bounding box so margins are equal; `--check` audits existing PNGs (margins, aspect-vs-content).
- `SKILL.md`: the field-guide and figure-embedding rules now require self-drawn figures to be produced with `draw_schematic` (no hand-written endpoints or `figsize`); one quality-gate item added. `references/04-evidence-and-style.md` and `templates/note-L2.md` point to the new rules.
- zh edition only; en edition sync pending.

## 1.4.18 — 2026-10-25

- Chinese and English editions synced to 1.4.18.
- Added the optional WeChat cover style "deep navy + gold phase circle": 900×383 main cover and 600×600 square cover; spec in `references/06-cover-style.md`.
- 1.4.17: §8 title is "Inspirations" (Chinese: 启发), not "Relation to My Research".
- 1.4.16: no bare numbered citations; important equations display, minor ones inline.
- 1.4.15: mechanism/conclusion derivations restate a cited equation even at short distance.
- 1.4.14: cross-section formula citations are restated as display math at first citation.
- 1.4.12: symbol-semantics check (definition page/type/normalization/dimension).
- 1.4.11: appendix first citations of numbered equations are expanded as display math.
- 1.4.10: necessary derivations take priority over the L3 length cap; report any overrun.
- 1.4.9: a formula's first appearance states which equations/approximation produce it.
- 1.4.8: substitution/differentiation/assignment/subtraction show intermediate results; "take X = …" states its basis.
- 1.4.7: new assumptions/ansätze are declared before the formula.
- 1.4.6: numbered equations first appear as display math with numbers.
- 1.4.5: symbol table goes after the field guide and before §0.
- 1.4.4: appendix derivations use display math.
- 1.4.3: underline only text; formulas stay outside `<u>`; appendix steps restate the target equation.
- 1.4.2: "not … but …" constructions are banned.
- 1.4.1: reader marks may point to derivation steps; Appendix 1 becomes "Terminology and Derivation Steps".
- 1.4.0: crop-check each figure edge; explain before editing files; length budget with separate counts (body / captions / appendix).

## 1.3.11 — 2026-10-22

- Reader-marked terms: `<u>term</u>$^{[n]}$` must be explained in `Appendix 1: Terminology` (definition, role, contrast); appendix does not count toward note length. The checker verifies that marks and entries match.
- 1.3.10: when a key claim uses linearization, the Taylor expansion (first-order term + remainder) must be written out.
- 1.3.9: key claims ("only if", "necessarily", "equivalent to") need a minimal mechanism (1–3 equations), one plain-language intuition, and the boundary where it fails.
- 1.3.8: composite starting expressions are layered: simplest case first (e.g. free-running `dφ/dt = 1/T`), then explain each added term (e.g. `Δf`).
- 1.3.7: every starting expression states its source: definition, established fact/conservation law, earlier result (Eq. x), or paper assumption.
- 1.3.6: clarified "no skipped steps": state the source equation and operation (substitution/expansion/averaging/integration/limit); basic algebra (moving terms, combining like terms) need not be expanded.
- 1.3.5: derivation blocks may not jump steps; appendix equations must be shown before being cited.
- 1.3.4: L2/L3 add a field guide before §0; original figures are cropped into `notes/figures/`, one figure per line, centered, captioned with figure number and page.
- 1.3.3: 4.3 derivations use paper-style prose (set/let/from…we get/therefore), no teaching-style step numbers or meta-commentary; proofreading pass for grammar.
- 1.3.2: each equation table is followed by a derivation process outside the table; formula-rendering rules (no CJK inside math, multi-line `$$`, `\lvert` in tables).
- 1.3.1: formula citation closure: if an equation is cited but not yet shown, write it at the citation site; range citations include only displayed equation numbers.

## 1.3.0 — 2026-10-21

- 4.3 gains `4.3.0 Derivation Chain`: goal, starting point, one-sentence chain, step table, optional dependency graph, alternative route.
- Each equation gains `Derivation motive` and a stronger `Relation to adjacent equations` field.

## 1.2.0 — 2026-10-21

- Section 7 restructured into `7.1 Limitations Acknowledged by the Authors` + `7.2 Further Limitations (My Additions)`; no 8-dimension scoring and no confidence rating.
- L3 sections renumbered: 11 Reproduction Plan (with runnable Python), 12 Formula and Derivation Verification.
- Removed review cards / todo section and all usage-scenario wording (meeting, report, course, etc.).
- Formula chain layer added to 4.3.

## 1.1.0 — 2026-10-21

- `authors` and `keywords` are checked; locators are deduplicated; §5 result numbers are deduplicated decimals/percentages; §5 requires baseline/ablation keywords.
- Abstract-only mode (`source_scope: abstract`, `--abstract`) with relaxed thresholds; `[Abstract]` locators.
- Matrix links are relative to the output directory; four manual columns left empty.
- Path errors return exit code 2.

## 1.0.0 — 2026-10-21

- Initial release: L1/L2/L3, evidence locators, four source tags, extraction tables, critical appraisal, comparison matrix, synthesis, research gaps, templates, self-check and matrix scripts.
