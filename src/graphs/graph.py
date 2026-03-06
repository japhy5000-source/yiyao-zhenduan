from langgraph.graph import StateGraph, END
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime
from coze_coding_utils.runtime_ctx.context import Context
from graphs.state import (
    GlobalState,
    GraphInput,
    GraphOutput
)
from graphs.nodes.swot_analysis_node import swot_analysis_node
from graphs.nodes.template_generation_node import template_generation_node
from graphs.nodes.document_output_node import document_output_node

# 创建状态图，指定工作流的入参和出参
builder = StateGraph(GlobalState, input_schema=GraphInput, output_schema=GraphOutput)

# 添加节点
# swot_analysis_node：优劣势分析节点（agent类型，使用大模型）
builder.add_node("swot_analysis", swot_analysis_node, metadata={
    "type": "agent",
    "llm_cfg": "config/swot_analysis_cfg.json"
})

# template_generation_node：执行模板生成节点（agent类型，使用大模型）
builder.add_node("template_generation", template_generation_node, metadata={
    "type": "agent",
    "llm_cfg": "config/template_generation_cfg.json"
})

# document_output_node：文档输出节点（task类型，整合内容并上传）
builder.add_node("document_output", document_output_node)

# 设置入口点
builder.set_entry_point("swot_analysis")

# 添加边（线性流程）
# swot_analysis -> template_generation -> document_output -> END
builder.add_edge("swot_analysis", "template_generation")
builder.add_edge("template_generation", "document_output")
builder.add_edge("document_output", END)

# 编译图
main_graph = builder.compile()
