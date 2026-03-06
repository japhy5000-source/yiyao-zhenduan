import os
import json
from jinja2 import Template
from langchain_core.runnables import RunnableConfig
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.runtime import Runtime
from coze_coding_utils.runtime_ctx.context import Context
from coze_coding_dev_sdk import LLMClient
from graphs.state import TemplateGenerationInput, TemplateGenerationOutput


def template_generation_node(state: TemplateGenerationInput, config: RunnableConfig, runtime: Runtime[Context]) -> TemplateGenerationOutput:
    """
    title: 执行模板生成
    desc: 生成7个执行文件模板（问题诊断表、打法优化路径表、控销风险防控表、竞品应对策略表、三个月落地执行计划表、连锁重新谈判要点表、激励政策调整表、最终打法定稿表）
    integrations: 大语言模型
    """
    ctx = runtime.context
    
    # 从配置文件读取LLM配置
    cfg_file = os.path.join(os.getenv("COZE_WORKSPACE_PATH"), config['metadata']['llm_cfg'])
    with open(cfg_file, 'r', encoding='utf-8') as fd:
        _cfg = json.load(fd)
    
    llm_config = _cfg.get("config", {})
    sp = _cfg.get("sp", "")
    up = _cfg.get("up", "")
    
    # 使用jinja2模板渲染用户提示词
    up_tpl = Template(up)
    user_prompt_content = up_tpl.render({
        "marketing_plan": state.marketing_plan,
        "swot_analysis": state.swot_analysis
    })
    
    # 初始化LLM客户端
    client = LLMClient(ctx=ctx)
    
    # 构建消息
    messages = [
        SystemMessage(content=sp),
        HumanMessage(content=user_prompt_content)
    ]
    
    # 调用LLM
    response = client.invoke(
        messages=messages,
        model=llm_config.get("model", "doubao-seed-2-0-pro-260215"),
        temperature=llm_config.get("temperature", 0.7),
        top_p=llm_config.get("top_p", 0.9),
        max_completion_tokens=llm_config.get("max_completion_tokens", 8192),
        thinking=llm_config.get("thinking", "disabled")
    )
    
    # 安全提取响应内容
    if isinstance(response.content, str):
        templates_content = response.content
    elif isinstance(response.content, list):
        if response.content and isinstance(response.content[0], str):
            templates_content = " ".join(response.content)
        else:
            text_parts = []
            for item in response.content:
                if isinstance(item, dict) and item.get("type") == "text":
                    text_parts.append(item.get("text", ""))
            templates_content = " ".join(text_parts)
    else:
        templates_content = str(response.content)
    
    # 构建execution_templates字典，包含完整的模板内容
    execution_templates = {
        "full_content": templates_content.strip(),
        "templates": templates_content.strip()
    }
    
    return TemplateGenerationOutput(execution_templates=execution_templates)
