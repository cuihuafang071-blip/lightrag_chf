本文件夹用于 v3.2 targeted upgrade 的 source collection 与 source grounding。

整理目标：
1. 对现有 PDF / CAJ 文件进行分类；
2. 建立 source inventory；
3. 建立 source-to-claim mapping；
4. 判断每个来源可支持哪些实验 claim；
5. 不修改原始 PDF；
6. 不写入正式 triples / paths；
7. 不运行实验；
8. 不把未核验来源标成 verified。

当前重点 claim：
- QV3_017：low pH / pH fluctuation 与鱼类健康、应激、摄食稳定的关系；
- QV3_029：water exchange / water quality fluctuation / post-water-exchange recovery boundary；
- QV3_018：ammonia abnormality / reduced feeding / water-quality testing boundary；
- background：多模态摄食行为识别、视觉-水质-声音融合、鱼群聚集度/活跃度监测。

Git / 公开仓库边界：
- 本目录中的 README 与文本模板可进入版本控制；
- 当前 source inventory 和 claim target 工作簿带有本机作者元数据，默认不进入公开仓库；
- `source/*.pdf` 与项目根目录下的 `source fulltexts/` 默认仅保留在本机；
- PDF 是否可重新下载、可公开访问或已合法获得，不等于拥有再分发全文的权限；
- 正式实验通过 source ID、书目信息、claim/evidence 记录和必要的摘录定位来保证可追溯性，不以公开上传全文为前提。
