## 项目概述
- **名称**: 营销方案诊断工作流
- **功能**: 基于营销方案文本进行专业诊断，输出优劣势分析和7个执行文件模板，生成可下载的诊断报告

### 节点清单
| 节点名 | 文件位置 | 类型 | 功能描述 | 分支逻辑 | 配置文件 |
|-------|---------|------|---------|---------|---------|
| swot_analysis | `nodes/swot_analysis_node.py` | agent | 优劣势分析（渠道、定位、毛利、风险、竞争力） | - | `config/swot_analysis_cfg.json` |
| template_generation | `nodes/template_generation_node.py` | agent | 生成7个执行文件模板 | - | `config/template_generation_cfg.json` |
| document_output | `nodes/document_output_node.py` | task | 整合内容并生成可下载文档 | - | - |

**类型说明**: task(task节点) / agent(大模型) / condition(条件分支) / looparray(列表循环) / loopcond(条件循环)

## 子图清单
无子图（本工作流为线性流程）

## 技能使用
- 节点`swot_analysis`使用技能：大语言模型 (LLM)
- 节点`template_generation`使用技能：大语言模型 (LLM)
- 节点`document_output`使用技能：对象存储 (S3 Storage)

## 工作流说明
本工作流接收营销方案文本作为输入，通过三个节点完成诊断报告生成：

1. **swot_analysis节点**: 使用大模型从渠道、定位、毛利、风险、竞争力五个维度深度分析营销方案的优劣势，输出结构化分析报告

2. **template_generation节点**: 基于原始方案和优劣势分析，生成7个执行文件模板：
   - 问题诊断表
   - 打法优化路径表
   - 控销风险防控表
   - 竞品应对策略表
   - 三个月落地执行计划表
   - 连锁重新谈判要点表
   - 激励政策调整表
   - 最终打法定稿表

3. **document_output节点**: 将优劣势分析和执行模板整合成Markdown文档，上传到对象存储，返回可下载的URL（有效期24小时）

## 输入输出
- **输入**: `marketing_plan` (string) - 营销方案文本内容
- **输出**: `final_report_url` (string) - 诊断报告文档URL

## 配置文件说明
- `config/swot_analysis_cfg.json`: 优劣势分析节点的LLM配置，包含系统提示词和用户提示词模板
- `config/template_generation_cfg.json`: 执行模板生成节点的LLM配置，包含系统提示词和用户提示词模板
