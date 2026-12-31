# 计分器输入

用 Python 3 标准库。每个可比任务或数据分组单独建一个 JSON。保持样本 ID 为字符串，保留前导零。所有标识来自材料，不得为了通过一致性检查给实际结果补造输入标识、版本或确认标记。

```json
{
  "mode":"labels",
  "versions":["v1","v2"],
  "manifest":[{"id":"01","input":"clip-a","rubric":"gold-v1","confirmed":true,"truth":["鸟","雨"]}],
  "before":[{"id":"01","input":"clip-a","rubric":"gold-v1","version":"v1","status":"ok","pred":["雨"]}],
  "after":[{"id":"01","input":"clip-a","rubric":"gold-v1","version":"v2","status":"ok","pred":["鸟","雨"]}]
}
```

- manifest 按 ID 给出独立基准。input 为实际内容指纹或源材料中稳定的输入标识，rubric 为对应真值及评分口径版本。confirmed 仅在真值和口径明确时为 true。清单、两版结果必须分别取证，脚本只比较传入字段，不能证明原始内容没被贴错标签。没有原始指纹时说明只核到了哪一层。
- labels 用归一化、去重后的非空标签字符串列表，已标静音用 []。结果行有 truth 时也与基准核对。pred 缺失或格式非法会计为失败。先查无效值，避免误将空响应转为 []。
- grades 用于已有逐条独立判定，包括人工按统一量表判断的输出。沿用以上结构，mode 改为 grades，清单省略 truth，结果行以布尔字段 "pass":true 或 false 替换 pred。confirmed 表示源判定和统一口径可核对，不代表重新核过音频或用户价值。严禁把尚未评分的输出当成已判错误，把缺评和争议 ID 标记为待裁决。只统计严格通过率，不计算标签精确率。
- status 必须明确为 ok、timeout、empty、error、missing。已有记录却缺少状态或状态未知时隔离。grades 响应为 ok 但缺少布尔判定时按缺评隔离。清单中存在且输入有效但一侧没有结果行，计该侧 missing。若缺失的是日志或评分资料而无法确认是否执行，将样本标待核，不当作模型失败。清单外 ID 单列，不进入清单分母。重复、错配、未确认都隔离。不能得出比值时返回 null。failures 只计响应异常，有效但答错看 details。
- 查看 outcomes 的 gain、loss、both_pass、both_fail 及 details 明细。输入不适用于该结构时沿用原始评分办法，自行写可复算逻辑，标明与默认计分的差异。
