from typing import Optional
from pydantic import BaseModel, Field


class GlobalState(BaseModel):
    """全局状态定义"""
    marketing_plan: str = Field(default="", description="营销方案文本")
    swot_analysis: str = Field(default="", description="优劣势分析结果")
    execution_templates: dict = Field(default={}, description="执行模板内容")
    final_report_url: str = Field(default="", description="最终报告URL")


class GraphInput(BaseModel):
    """工作流的输入"""
    marketing_plan: str = Field(..., description="营销方案文本内容")


class GraphOutput(BaseModel):
    """工作流的输出"""
    final_report_url: str = Field(..., description="诊断报告文档URL")


class SWOTAnalysisInput(BaseModel):
    """优劣势分析节点的输入"""
    marketing_plan: str = Field(..., description="营销方案文本")


class SWOTAnalysisOutput(BaseModel):
    """优劣势分析节点的输出"""
    swot_analysis: str = Field(..., description="优劣势分析结果（渠道、定位、毛利、风险、竞争力）")


class TemplateGenerationInput(BaseModel):
    """执行模板生成节点的输入"""
    marketing_plan: str = Field(..., description="营销方案文本")
    swot_analysis: str = Field(..., description="优劣势分析结果")


class TemplateGenerationOutput(BaseModel):
    """执行模板生成节点的输出"""
    execution_templates: dict = Field(..., description="7个执行模板内容")


class DocumentOutputInput(BaseModel):
    """文档输出节点的输入"""
    swot_analysis: str = Field(..., description="优劣势分析结果")
    execution_templates: dict = Field(..., description="执行模板内容")


class DocumentOutputOutput(BaseModel):
    """文档输出节点的输出"""
    final_report_url: str = Field(..., description="最终报告文档URL")
