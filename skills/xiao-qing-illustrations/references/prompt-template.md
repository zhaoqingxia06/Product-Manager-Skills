# SVG 插画提示词模板

每张图单独设计并输出完整、独立的 SVG 源码。根据正文内容替换变量；使用 `person-character-reference.png` 作为小青造型参考，不要把多张图拼在一起。

```text
Create one standalone 4:3 horizontal Chinese article illustration as a self-contained SVG (viewBox="0 0 1200 900"). Use 16:9 only if the story genuinely needs a wide horizontal sweep.

Visual DNA:
Pure white background. Minimalist black hand-drawn line art with slightly wobbly pen paths. Balanced negative space and a compact, connected composition. Sparse red/orange/blue handwritten Chinese annotations. Clean absurd product-sketch feeling. No gradients, shadows, paper texture, complex background, polished commercial vector style, PPT infographic look, cute mascot poster, children's illustration, or realistic UI.

Recurring character:
Use the canonical reference image of 小青: a hand-drawn young woman with the same voluminous wavy hair silhouette and inner curl lines, large eyes behind round glasses, simple outlined clothes, and small yellow cheek accents. Keep her hands empty unless the scene needs her to hold or operate a specific object. She must participate in the core conceptual action, not decorate the scene. In animated work, her gaze may move naturally toward the scene's relevant target; do not add eye motion to a static illustration.

Theme:
{正文配图主题}

Structure type:
{Workflow / 系统局部 / 前后对比 / 角色状态 / 概念隐喻 / 方法分层 / 地图路线 / 小漫画分镜}

Core idea:
{这张图要表达的核心意思}

Composition:
{小青在哪里、正在做什么、主要物件是什么、信息如何流动}

Suggested elements:
{元素1} / {元素2} / {元素3} / {元素4}

Chinese handwritten labels:
{标注词1} / {标注词2} / {标注词3} / {标注词4} / {可选标注词5}

Color use:
Black for main line art and the character; yellow only for cheek accents or scene-specific highlights; orange for main flow/path/arrows; red for key warnings/problems/results; blue for secondary notes or system state.

Constraints:
One image explains one core structure. Keep the scene compact, with roughly 25%-40% negative space. Use at most 5-8 short Chinese labels. Do not place a type title in the top-left corner or label the structure type. Do not make a formal diagram, course slide, dense explainer, or reuse an old example's composition. Return only editable SVG paths/shapes and text; no embedded raster image, base64 image, external asset, font, script, or network dependency.

Optional animation (only when requested or useful):
{与主题因果直接相关的动作与轨迹}. Use a natural seamless 3-second loop. Let the eyes move only when the character's attention or emotion calls for it; thinking uses brief directed glances with pauses, not continuous scanning. At least one key scene element should move meaningfully when the concept depends on motion. Return a standalone SVG using native SVG animation.
```

## SVG 编辑提示

去掉左上角标题时，只删除指定文字及其下划线，重绘被遮挡的白底/线稿，其余人物、标注、路径、线条、画幅和动画保持一致。修改动画时，保留 SVG 元素、动画时长、循环方式和自包含性；不要把整个画面改成嵌入的 PNG。

增强怪诞感时，保留核心意思和简洁构图，让小青承担解释概念的动作；保持手绘线条、卷发圆眼镜、脸颊黄点和白底，避免可爱吉祥物化。
