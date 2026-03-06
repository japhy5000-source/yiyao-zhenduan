import os
from datetime import datetime
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime
from coze_coding_utils.runtime_ctx.context import Context
from coze_coding_dev_sdk.s3 import S3SyncStorage
from graphs.state import DocumentOutputInput, DocumentOutputOutput


def document_output_node(state: DocumentOutputInput, config: RunnableConfig, runtime: Runtime[Context]) -> DocumentOutputOutput:
    """
    title: 文档输出
    desc: 将优劣势分析和执行模板整合成Markdown文档，并上传到对象存储
    integrations: 对象存储
    """
    ctx = runtime.context
    
    # 生成Markdown文档内容
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    markdown_content = f"""# 营销方案诊断报告

生成时间：{timestamp}

---

{state.swot_analysis}

---

{state.execution_templates.get('full_content', '')}

---

## 报告说明

本报告由营销方案诊断系统自动生成，包含优劣势分析和7个执行文件模板。
报告内容基于提供的营销方案进行深度分析，所有建议仅供参考，实际执行时请根据具体情况进行调整。

如有疑问，请结合实际情况进行二次论证和调整。
"""
    
    # 初始化对象存储
    storage = S3SyncStorage(
        endpoint_url=os.getenv("COZE_BUCKET_ENDPOINT_URL"),
        access_key="",
        secret_key="",
        bucket_name=os.getenv("COZE_BUCKET_NAME"),
        region="cn-beijing"
    )
    
    # 生成文件名
    timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"marketing_diagnosis_report_{timestamp_str}.md"
    
    # 上传文件到对象存储
    file_key = storage.upload_file(
        file_content=markdown_content.encode('utf-8'),
        file_name=file_name,
        content_type="text/markdown; charset=utf-8"
    )
    
    # 生成可访问的URL（有效期24小时）
    report_url = storage.generate_presigned_url(
        key=file_key,
        expire_time=86400
    )
    
    return DocumentOutputOutput(final_report_url=report_url)
