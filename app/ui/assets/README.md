# 最终界面素材目录

设计方提供的透明素材放入以下目录：

```text
app/ui/assets/images/
app/ui/assets/icons/
app/ui/assets/fonts/
```

建议文件名：

```text
images/reactor_body.png
images/reactor_liquid_mask.png
images/reactor_mixer_shaft.png
images/reactor_mixer_blade.png
images/material_tank_body.png
images/valve_closed.png
images/valve_open.png
images/pump.png
icons/logo.svg
icons/trend.svg
icons/records.svg
icons/recipe.svg
```

要求：

- PNG 必须为透明背景。
- 反应釜空罐体建议高度不低于 600 px。
- 原料罐空罐体建议高度不低于 400 px。
- 搅拌轴、叶片和液体层必须单独导出。
- 打开和关闭阀门应保持相同画布尺寸和锚点位置。
- SVG 文字需要转曲，避免现场电脑字体缺失。
- 不要把设备名称、重量、温度等动态文字合并到图片中。

当前 QML 使用程序绘制的占位设备组件。素材到位后替换
`MaterialTank.qml` 和 `ReactorVessel.qml` 的视觉层即可。
