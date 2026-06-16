const C = {
  navy: "#123D78",
  blue: "#2468B4",
  pale: "#EEF4FB",
  line: "#C9D7E8",
  ink: "#1C2D43",
  muted: "#65758A",
  white: "#FFFFFF",
  red: "#B83232",
  redPale: "#FFF3F3",
};
const FONT = "PingFang SC";

function base(presentation, ctx, chapter, title) {
  const slide = presentation.slides.add();
  ctx.addShape(slide, { left: 0, top: 0, width: 1280, height: 720, fill: C.white });
  ctx.addShape(slide, { left: 0, top: 0, width: 1280, height: 68, fill: C.navy });
  ctx.addText(slide, {
    text: chapter,
    left: 48, top: 17, width: 180, height: 34,
    fontSize: 17, bold: true, color: "#DCEAFF", typeface: FONT, valign: "middle",
  });
  ctx.addText(slide, {
    text: title,
    left: 235, top: 12, width: 930, height: 44,
    fontSize: 27, bold: true, color: C.white, typeface: FONT, valign: "middle",
  });
  ctx.addShape(slide, { left: 48, top: 94, width: 6, height: 34, fill: C.blue });
  ctx.addText(slide, {
    text: title,
    left: 68, top: 92, width: 1080, height: 38,
    fontSize: 23, bold: true, color: C.navy, typeface: FONT, valign: "middle",
  });
  ctx.addShape(slide, { left: 48, top: 142, width: 1184, height: 1, fill: C.line });
  ctx.addText(slide, {
    text: `反应釜监控系统软件建设方案  |  V4.0  |  ${ctx.slideNumber}`,
    left: 650, top: 687, width: 582, height: 18,
    fontSize: 10, color: C.muted, typeface: FONT, align: "right",
  });
  return slide;
}

function text(slide, ctx, value, left, top, width, height, size = 20, opts = {}) {
  return ctx.addText(slide, {
    text: value, left, top, width, height,
    fontSize: size,
    bold: opts.bold ?? false,
    color: opts.color ?? C.ink,
    typeface: FONT,
    fill: opts.fill ?? "#00000000",
    align: opts.align ?? "left",
    valign: opts.valign ?? "top",
    insets: opts.insets ?? { left: 0, right: 0, top: 0, bottom: 0 },
    line: opts.line ?? ctx.line("#00000000", 0),
  });
}

function bullets(slide, ctx, items, top = 170, size = 19, lineHeight = 47) {
  items.forEach((item, i) => {
    const y = top + i * lineHeight;
    ctx.addShape(slide, { geometry: "ellipse", left: 68, top: y + 10, width: 8, height: 8, fill: C.blue });
    text(slide, ctx, item, 92, y, 1100, lineHeight - 2, size, { valign: "middle" });
  });
}

function numbered(slide, ctx, items, top = 165, size = 19, lineHeight = 58) {
  items.forEach((item, i) => {
    const y = top + i * lineHeight;
    ctx.addShape(slide, { geometry: "ellipse", left: 64, top: y + 7, width: 31, height: 31, fill: C.blue });
    text(slide, ctx, String(i + 1), 64, y + 7, 31, 31, 14, {
      bold: true, color: C.white, align: "center", valign: "middle",
    });
    text(slide, ctx, item, 112, y, 1080, lineHeight - 4, size, { valign: "middle" });
  });
}

function table(slide, ctx, headers, rows, widths, top = 165, rowHeight = 49, size = 17) {
  let x = 62;
  headers.forEach((h, i) => {
    ctx.addShape(slide, { left: x, top, width: widths[i], height: rowHeight, fill: C.navy, line: ctx.line(C.white, 1) });
    text(slide, ctx, h, x + 8, top, widths[i] - 16, rowHeight, size, {
      bold: true, color: C.white, align: "center", valign: "middle",
    });
    x += widths[i];
  });
  rows.forEach((row, r) => {
    x = 62;
    row.forEach((cell, i) => {
      const y = top + (r + 1) * rowHeight;
      ctx.addShape(slide, {
        left: x, top: y, width: widths[i], height: rowHeight,
        fill: r % 2 ? C.pale : C.white, line: ctx.line(C.line, 1),
      });
      text(slide, ctx, String(cell), x + 10, y, widths[i] - 20, rowHeight, size, {
        align: i === 0 ? "center" : "left", valign: "middle",
      });
      x += widths[i];
    });
  });
}

function note(slide, ctx, value, top = 560, warning = false) {
  ctx.addShape(slide, {
    left: 62, top, width: 1156, height: 82,
    fill: warning ? C.redPale : C.pale,
    line: ctx.line(warning ? C.red : C.line, warning ? 2 : 1),
  });
  text(slide, ctx, value, 86, top + 14, 1108, 54, 17, {
    bold: warning, color: warning ? C.red : C.ink, valign: "middle",
  });
}

function subhead(slide, ctx, value, top) {
  text(slide, ctx, value, 62, top, 1120, 34, 20, { bold: true, color: C.blue });
}

function cover(presentation, ctx) {
  const slide = presentation.slides.add();
  ctx.addShape(slide, { left: 0, top: 0, width: 1280, height: 720, fill: C.white });
  ctx.addShape(slide, { left: 0, top: 0, width: 1280, height: 18, fill: C.navy });
  ctx.addShape(slide, { left: 72, top: 116, width: 8, height: 350, fill: C.blue });
  text(slide, ctx, "反应釜监控系统", 118, 150, 950, 76, 48, { bold: true, color: C.navy });
  text(slide, ctx, "软件建设方案", 118, 242, 950, 65, 38, { bold: true, color: C.blue });
  ctx.addShape(slide, { left: 118, top: 343, width: 180, height: 3, fill: C.blue });
  text(slide, ctx, "软件建设最终方案确认", 118, 382, 700, 42, 23, { color: C.ink });
  text(slide, ctx, "版本：V4.0\n日期：2026年6月14日", 118, 514, 400, 74, 18, { color: C.muted });
  text(slide, ctx, "以软件功能确认、现场实施和后续验收为沟通依据", 118, 625, 900, 30, 16, { color: C.muted });
  return slide;
}

function page02(presentation, ctx) {
  const s = base(presentation, ctx, "第一章", "项目概述");
  text(s, ctx, "本系统部署在生产现场电脑上，通过采集现有反应釜的重量、温度数据，以工艺流程图的方式展示反应釜、原料罐、管线、阀门、搅拌及物料变化情况，同时提供历史趋势、历史记录和配方维护等功能。", 68, 180, 1135, 125, 23);
  text(s, ctx, "系统以“数据采集、状态展示、过程记录和历史查询”为主要建设目标，不直接控制现场阀门、电机、泵等生产设备。", 68, 350, 1135, 105, 23);
  note(s, ctx, "系统部署方式：生产现场电脑单机运行；软件定位：监控、展示、记录和查询，不直接控制生产设备。", 520);
  return s;
}

function page03(presentation, ctx) {
  const s = base(presentation, ctx, "第二章", "建设目标");
  numbered(s, ctx, [
    "将现场反应釜重量和温度数据以及搅拌状态集中显示在监控电脑上。",
    "通过动态图形直观展示不同反应釜的生产状态。",
    "根据重量变化和配方顺序，辅助判断当前加料物料和工艺阶段。",
    "对重量、温度和搅拌状态进行自动记录。",
    "支持按反应釜和时间范围查询历史数据。",
    "支持甲方自行维护产品配方和加料步骤（半自主，结合反应釜监控画面的连线）。",
    "显示现场设备通讯、数据存储等系统运行状态。",
    "为后续增加批次管理、报表和其他生产功能预留扩展条件。",
  ], 155, 18, 62);
  return s;
}

function page04(presentation, ctx) {
  const s = base(presentation, ctx, "第三章", "3.1 监控设备范围");
  text(s, ctx, "本期软件共监控8台反应釜，分为两个监控画面。", 62, 165, 1120, 42, 20);
  text(s, ctx, "第一组：1-5号反应釜", 62, 225, 500, 34, 20, { bold: true, color: C.blue });
  table(s, ctx, ["序号", "反应釜编号"], [["1", "RC-25-1"], ["2", "RC-25-2"], ["3", "RC-25-3"], ["4", "RC-25-4"], ["5", "RC-25-5"]], [180, 390], 266, 46, 17);
  text(s, ctx, "第二组：1-3号反应釜", 650, 225, 550, 34, 20, { bold: true, color: C.blue });
  let xOffset = 650;
  [["序号", "反应釜编号"], ["1", "RC-5"], ["2", "RC-5-1"], ["3", "RC-5-2"]].forEach((row, r) => {
    let x = xOffset;
    row.forEach((cell, i) => {
      const widths = [150, 400];
      const y = 266 + r * 46;
      ctx.addShape(s, { left: x, top: y, width: widths[i], height: 46, fill: r === 0 ? C.navy : (r % 2 ? C.white : C.pale), line: ctx.line(r === 0 ? C.white : C.line, 1) });
      text(s, ctx, cell, x + 8, y, widths[i] - 16, 46, 17, { bold: r === 0, color: r === 0 ? C.white : C.ink, align: i === 0 ? "center" : "left", valign: "middle" });
      x += widths[i];
    });
  });
  note(s, ctx, "第二组页面名称暂按设计稿使用“1-3号反应釜”，最终名称可由双方在交付前统一确认。", 560);
  return s;
}

function page05(presentation, ctx) {
  const s = base(presentation, ctx, "第三章", "3.2 物料范围");
  text(s, ctx, "系统目前按设计稿配置以下12种固定物料：", 62, 165, 1100, 35, 20);
  table(s, ctx, ["序号", "界面显示名称", "序号", "界面显示名称"], [
    ["1", "SO₄", "7", "SMS-3"], ["2", "H₂O", "8", "柠檬YG"], ["3", "2号液体①", "9", "SMS1-200"],
    ["4", "2号液体②", "10", "SMS2-200"], ["5", "2号物剂", "11", "Al(OH)₃"], ["6", "SMS-9", "12", "H₂SO₄"],
  ], [130, 440, 130, 440], 220, 50, 18);
  note(s, ctx, "上述物料名称以甲方最终确认结果为准。软件支持后续调整显示名称。（但是标号已跟画面上的原料罐关联，不支持随意修改）", 560);
  return s;
}

function page06(presentation, ctx) {
  const s = base(presentation, ctx, "第四章", "系统总体结构");
  numbered(s, ctx, [
    "数据采集部分：从现场称重仪表和温度仪表读取重量、温度、搅拌状态及通讯状态。",
    "实时监控部分：以工艺流程图显示原料罐、反应釜、管线、阀门、搅拌及实时数据。",
    "数据判断部分：根据重量变化、配方顺序和现场标定参数，对加料物料、阀门动画及转料状态进行辅助判断；搅拌状态通过现场新增的继电器或传感器反馈进行判断。",
    "历史存储部分：在本机数据库中保存重量、温度和状态记录。",
    "查询与配置部分：提供趋势查询、记录查询和配方配置功能。",
  ], 165, 19, 82);
  note(s, ctx, "系统采用单机部署方式，不依赖互联网，可在现场电脑上独立运行。", 590);
  return s;
}

function page07(presentation, ctx) {
  const s = base(presentation, ctx, "第五章", "5.1 统一顶部导航");
  text(s, ctx, "所有页面使用统一顶部导航，显示：", 62, 165, 1120, 38, 20);
  bullets(s, ctx, ["系统名称。", "公司名称。", "两个反应釜分组切换按钮。", "趋势入口。", "记录入口。", "配方入口。", "当前系统时间。", "通讯状态。"], 220, 19, 48);
  ctx.addShape(s, { left: 62, top: 620, width: 1156, height: 48, fill: C.pale, line: ctx.line(C.line, 1) });
  text(s, ctx, "点击相应按钮即可在不同监控画面和功能页面之间切换。", 86, 620, 1108, 48, 16, { valign: "middle" });
  return s;
}

function page08(presentation, ctx) {
  const s = base(presentation, ctx, "第五章", "5.2 1-5号反应釜实时监控页面");
  text(s, ctx, "该页面集中展示RC-25-1至RC-25-5五台反应釜。主要内容包括：", 62, 165, 1120, 40, 20);
  numbered(s, ctx, [
    "10个原料罐及对应物料名称。", "原料罐与反应釜之间的工艺管线。", "各反应釜的实时重量。",
    "各反应釜的实时温度。", "当前加料计时。", "反应釜搅拌动画。",
    "当前物料对应管线的流动动画。", "阀门状态的动态图形显示。", "反应釜底部公共管线及泵的状态动画。",
  ], 215, 17, 43);
  note(s, ctx, "当软件判断某台反应釜正在加料时，对应物料管线高亮并播放流动动画，同时显示相应阀门状态；搅拌动画根据现场继电器或传感器反馈信号独立显示。", 585);
  return s;
}

function page09(presentation, ctx) {
  const s = base(presentation, ctx, "第五章", "5.3 1-3号反应釜实时监控页面");
  text(s, ctx, "该页面展示RC-5、RC-5-1、RC-5-2三台关联反应釜。主要内容包括：", 62, 165, 1120, 40, 20);
  numbered(s, ctx, [
    "Al(OH)₃、H₂O、H₂SO₄三个原料罐。",
    "三台反应釜的实时重量。",
    "原料进入反应釜的管线关系。",
    "RC-5向RC-5-1或RC-5-2转料的动态展示。",
    "RC-5-1和RC-5-2进入下一程序的流程展示。",
    "搅拌和管线流动动画。",
  ], 225, 19, 58);
  note(s, ctx, "第二组实时监控页面不显示温度，只显示三台反应釜的实时重量及相关工艺状态。", 590);
  return s;
}

function page10(presentation, ctx) {
  const s = base(presentation, ctx, "第五章", "5.4 趋势页面 / 5.5 记录页面");
  subhead(s, ctx, "5.4 趋势页面", 165);
  text(s, ctx, "趋势页面用于查看指定反应釜在一段时间内的数据变化。页面显示：", 62, 210, 1120, 40, 19);
  numbered(s, ctx, ["重量变化趋势。", "温度变化趋势。", "搅拌运行和停止状态。"], 260, 18, 48);
  text(s, ctx, "趋势页面便于现场人员查看重量变化过程、温度变化过程及设备状态变化时间。", 62, 415, 1120, 38, 18);
  subhead(s, ctx, "5.5 记录页面", 475);
  text(s, ctx, "记录页面用于查询和查看历史数据，支持重量记录、温度记录和搅拌记录；支持分页查看，并包含“导出记录”功能。", 62, 520, 1120, 78, 19);
  return s;
}

function page11(presentation, ctx) {
  const s = base(presentation, ctx, "第五章", "5.6 配方配置页面");
  text(s, ctx, "配方页面用于甲方维护固定配方下的加料流程。配方名称、适用反应釜、原料罐与物料对应关系以及画面管线关系在系统实施时固定，不作为甲方日常可修改内容。", 62, 165, 1120, 85, 20);
  text(s, ctx, "甲方可在当前反应釜、原料罐及既定管线框架内设置：", 62, 280, 1120, 36, 20);
  numbered(s, ctx, [
    "目标温度下限。", "目标温度上限。", "加料步骤顺序。",
    "每一步使用的物料。", "每一步目标加料重量。", "每一步参考加料时间。",
  ], 330, 18, 48);
  ctx.addShape(s, { left: 62, top: 625, width: 1156, height: 45, fill: C.pale, line: ctx.line(C.line, 1) });
  text(s, ctx, "甲方可对配方步骤进行新增、修改和删除，并保存配置。", 86, 625, 1108, 45, 16, { valign: "middle" });
  return s;
}

function page12(presentation, ctx) {
  const s = base(presentation, ctx, "第五章", "5.6 配方配置范围说明");
  ctx.addShape(s, { left: 62, top: 180, width: 1156, height: 160, fill: C.redPale, line: ctx.line(C.red, 2) });
  text(s, ctx, "步骤物料只能在该反应釜当前已经连接的原料罐范围内选择。", 92, 215, 1096, 90, 27, { bold: true, color: C.red, valign: "middle" });
  ctx.addShape(s, { left: 62, top: 380, width: 1156, height: 205, fill: C.pale, line: ctx.line(C.blue, 2) });
  text(s, ctx, "如果需要增加新的物料来源、选择当前管线未连接的物料、改变适用反应釜，或者改变原料罐与物料的对应关系，则需要同步修改监控页面的管线和动画逻辑，由程序开发人员根据新需求调整。", 92, 412, 1096, 145, 24, { bold: true, color: C.ink, valign: "middle" });
  return s;
}

function page13(presentation, ctx) {
  const s = base(presentation, ctx, "第六章", "6.1 甲方日常可自行设置");
  text(s, ctx, "为方便生产调整，系统将部分参数开放给甲方自行维护。以下内容属于正常生产配置：", 62, 160, 1120, 40, 18);
  table(s, ctx, ["配置内容", "甲方可执行操作", "使用说明"], [
    ["物料名称", "修改", "修改目前显示的物料名称"],
    ["目标温度范围", "修改上下限", "用于显示配方工艺要求，不直接控制加热设备"],
    ["加料步骤", "新增、删除、调整", "必须在当前反应釜既定管线框架内维护"],
    ["步骤物料", "选择", "只能选择当前反应釜已连接原料罐对应的物料"],
    ["目标加料重量", "修改", "单位为kg"],
    ["参考加料时间", "修改", "用于界面显示和生产参考"],
    ["历史查询时间", "自由选择", "支持快捷时间和自定义时间"],
    ["查询反应釜", "自由选择", "趋势和记录页面均可选择"],
  ], [270, 290, 600], 220, 48, 16);
  return s;
}

function page14(presentation, ctx) {
  const s = base(presentation, ctx, "第六章", "6.2 甲方可提出修改，需程序调整配置");
  text(s, ctx, "以下内容在首次实施时统一配置。配置完成后，页面结构和业务关系原则上固定，不在软件中开放重新配置。如确需变更，应由甲方提出需求，再由程序开发人员同步修改页面管线、动画关系和程序逻辑。", 62, 160, 1120, 76, 18);
  table(s, ctx, ["配置内容", "调整原因"], [
    ["适用反应釜", "与固定管线和反应釜画面对应，配置后不开放选择"],
    ["原料罐与物料对应关系", "会直接影响画面管线、物料判断和动画关系"],
    ["工艺基准重量", "是根据反应釜重量判断加料步骤的重要基础"],
    ["加料开始判断阈值", "需要结合现场称重波动调试"],
    ["加料停止稳定时间", "需要结合现场加料速度调试"],
    ["页面分组名称", "可按甲方现场编号习惯统一"],
    ["历史数据保留时间", "需要结合电脑存储空间确定"],
  ], [370, 790], 260, 43, 16);
  ctx.addShape(s, { left: 62, top: 620, width: 1156, height: 50, fill: C.pale, line: ctx.line(C.line, 1) });
  text(s, ctx, "这些参数在现场调试完成后原则上保持稳定。确需调整时，应先记录原参数，避免影响状态判断。", 86, 620, 1108, 50, 16, { valign: "middle" });
  return s;
}

function page15(presentation, ctx) {
  const s = base(presentation, ctx, "第六章", "6.3 仅限技术人员设置");
  text(s, ctx, "以下内容属于硬件通讯和系统基础参数，不建议普通操作人员修改：", 62, 160, 1120, 40, 19);
  table(s, ctx, ["配置内容", "说明"], [
    ["串口或网络通讯方式", "根据现场采集设备确定"],
    ["仪表通讯地址", "对应称重和温度仪表的设备地址"],
    ["波特率、校验位、停止位", "必须与现场仪表保持一致"],
    ["Modbus寄存器地址", "由仪表协议确定"],
    ["数据类型和字节顺序", "配置错误会导致读数异常"],
    ["数据有效范围", "用于识别异常值"],
    ["数据库路径与备份参数", "影响数据安全"],
    ["软件启动和系统自启动", "由安装人员配置"],
  ], [420, 740], 220, 49, 17);
  return s;
}

function page16(presentation, ctx) {
  const s = base(presentation, ctx, "第七章", "7.1 加料状态判断");
  text(s, ctx, "现场反应釜提供重量和温度数据；搅拌状态计划通过新增继电器或传感器反馈获取。阀门和泵暂不接入真实状态反馈。", 62, 165, 1120, 65, 20);
  text(s, ctx, "软件将根据反应釜重量在一定时间内的持续变化，辅助判断反应釜是否正在加料：", 62, 260, 1120, 40, 20);
  bullets(s, ctx, [
    "重量持续增加：判断为正在加料。",
    "重量保持稳定：判断为加料停止或处于稳定状态。",
    "重量持续下降：判断为出料或转料状态。",
    "通讯中断：停止状态判断并显示离线。",
  ], 320, 20, 55);
  note(s, ctx, "软件会对重量数据进行平滑处理，减少称重波动造成的动画频繁切换。", 580);
  return s;
}

function page17(presentation, ctx) {
  const s = base(presentation, ctx, "第七章", "7.2 当前物料判断：判断依据");
  note(s, ctx, "重点说明：当前物料不是由原料罐或阀门传感器直接识别，而是软件根据固定配方顺序、反应釜重量变化和累计重量区间进行判断。该功能成立的前提是现场严格按照配置顺序加料，并且不跳步、不同时加入两种物料。", 165, true);
  text(s, ctx, "当前物料根据以下条件综合判断：", 62, 285, 1120, 38, 20);
  numbered(s, ctx, [
    "系统中已配置的固定配方步骤顺序。",
    "每一步的目标加料重量。",
    "反应釜工艺开始时的基准重量。",
    "当前反应釜累计重量。",
    "现场调试确认的重量判断范围。",
  ], 340, 19, 53);
  return s;
}

function page18(presentation, ctx) {
  const s = base(presentation, ctx, "第七章", "7.2 当前物料判断：生产前提");
  text(s, ctx, "该判断基于以下生产前提：", 62, 175, 1120, 38, 21);
  bullets(s, ctx, [
    "现场按照配方顺序加料。",
    "不跳过工艺步骤。",
    "不同时加入两种物料。",
  ], 240, 21, 62);
  ctx.addShape(s, { left: 62, top: 465, width: 1156, height: 145, fill: C.redPale, line: ctx.line(C.red, 2) });
  text(s, ctx, "如果现场发生跳步、同时加料、临时改变顺序，或实际加料重量与配置差异较大，仅依靠反应釜重量无法准确识别真实物料，软件显示结果可能与现场实际情况不一致。", 92, 495, 1096, 86, 22, { bold: true, color: C.red, valign: "middle" });
  return s;
}

function page19(presentation, ctx) {
  const s = base(presentation, ctx, "第七章", "7.3 阀门和管线动画");
  note(s, ctx, "重点说明：阀门和管线动画是根据当前物料判断结果生成的模拟状态，不是现场阀门开关量的真实反馈。画面中的“阀门打开”和“管线流动”仅用于生产过程可视化。", 165, true);
  text(s, ctx, "阀门和管线动画根据软件判断的当前加料步骤显示：", 62, 295, 1120, 38, 20);
  bullets(s, ctx, [
    "当前物料对应管线显示流动。",
    "对应入口阀门显示打开状态。",
    "其他管线和阀门保持静止或关闭状态。",
  ], 355, 20, 62);
  note(s, ctx, "如果现场未按固定配方顺序操作，阀门和管线动画也可能与实际操作不一致。", 585, true);
  return s;
}

function page20(presentation, ctx) {
  const s = base(presentation, ctx, "第七章", "7.4 搅拌状态");
  text(s, ctx, "搅拌状态不再根据重量变化进行推断。现场需要增加继电器辅助触点、运行反馈传感器或其他可读取的开关量信号，用于判断搅拌电机是否实际运行。", 62, 165, 1120, 85, 21);
  text(s, ctx, "软件根据该真实反馈信号显示：", 62, 285, 1120, 38, 20);
  bullets(s, ctx, [
    "搅拌运行时，反应釜显示搅拌动画。",
    "搅拌停止时，动画停止。",
    "搅拌状态变化写入历史记录。",
    "搅拌反馈信号中断或异常时，页面显示状态异常。",
  ], 345, 20, 58);
  note(s, ctx, "具体信号取得方式、接线方法和采集模块型号在单独的硬件改造方案中说明。", 600);
  return s;
}

function page21(presentation, ctx) {
  const s = base(presentation, ctx, "第八章", "数据采集与存储");
  subhead(s, ctx, "8.1 数据采集", 165);
  bullets(s, ctx, [
    "系统默认每1分钟读取一次现场重量和温度数据。",
    "采集周期可由技术人员根据现场通讯情况调整。",
    "通讯异常时，页面显示设备离线或通讯异常。",
    "通讯恢复后，软件自动恢复数据读取，无需重新启动。",
  ], 205, 17, 39);
  subhead(s, ctx, "8.2 历史记录", 375);
  bullets(s, ctx, [
    "系统默认每5分钟保存一条历史记录。",
    "每条历史记录包含重量、温度、通讯质量、物料判断状态和搅拌反馈状态。",
    "趋势和记录页面读取本机历史数据库。",
    "系统时间以监控电脑时间为准。",
  ], 415, 17, 39);
  subhead(s, ctx, "8.3 数据存储", 580);
  text(s, ctx, "数据保存在现场电脑本机，不依赖外部服务器和互联网；数据库支持定期备份；甲方应保证监控电脑正常供电，并避免随意删除软件数据目录。", 62, 618, 1120, 56, 17);
  return s;
}

function stageBlock(s, ctx, titleValue, bulletsValue, result, left) {
  ctx.addShape(s, { left, top: 165, width: 550, height: 440, fill: C.white, line: ctx.line(C.line, 1) });
  ctx.addShape(s, { left, top: 165, width: 550, height: 58, fill: C.pale });
  text(s, ctx, titleValue, left + 22, 175, 506, 38, 21, { bold: true, color: C.navy, valign: "middle" });
  bulletsValue.forEach((v, i) => {
    ctx.addShape(s, { geometry: "ellipse", left: left + 26, top: 252 + i * 50, width: 7, height: 7, fill: C.blue });
    text(s, ctx, v, left + 48, 238 + i * 50, 470, 40, 17, { valign: "middle" });
  });
  ctx.addShape(s, { left: left + 22, top: 520, width: 506, height: 1, fill: C.line });
  text(s, ctx, `阶段成果：${result}`, left + 22, 542, 506, 46, 17, { bold: true, color: C.blue, valign: "middle" });
}

function page22(presentation, ctx) {
  const s = base(presentation, ctx, "第九章", "实施方式：第一、第二阶段");
  stageBlock(s, ctx, "9.1 第一阶段：模拟数据及界面确认", [
    "按最终设计稿完成软件页面。",
    "使用模拟重量和温度数据运行。",
    "确认设备数量、编号、物料名称和页面布局。",
    "确认管线、阀门和搅拌动画表现。",
    "确认趋势、记录和配方页面。",
  ], "形成可独立运行的软件演示版本。", 62);
  stageBlock(s, ctx, "9.2 第二阶段：现场数据接入", [
    "依据单独编制的硬件改造方案完成数据接口联调。",
    "配置重量、温度和搅拌反馈点位。",
    "逐台核对软件读数和现场仪表读数。",
    "验证通讯中断和自动恢复。",
  ], "8台反应釜真实数据正常接入。", 668);
  return s;
}

function page23(presentation, ctx) {
  const s = base(presentation, ctx, "第九章", "实施方式：第三、第四阶段");
  stageBlock(s, ctx, "9.3 第三阶段：工艺参数标定", [
    "确认工艺基准重量。",
    "调整重量变化判断阈值。",
    "调整加料停止稳定时间。",
    "核对当前物料判断。",
    "验证RC-5转料判断。",
  ], "软件动画和状态显示与正常生产过程基本一致。", 62);
  stageBlock(s, ctx, "9.4 第四阶段：试运行与交付", [
    "现场连续试运行。",
    "修正发现的问题。",
    "完成Windows电脑安装。",
    "配置软件自动启动和数据库备份。",
    "对甲方操作人员进行使用培训。",
  ], "软件正式交付使用。", 668);
  return s;
}

function page24(presentation, ctx) {
  const s = base(presentation, ctx, "第十、十一章", "交付内容与方案说明");
  subhead(s, ctx, "十、交付内容", 165);
  numbered(s, ctx, [
    "反应釜监控系统安装程序。", "软件运行文件及必要配置。", "本地数据库。", "初始反应釜、物料及配方配置。",
    "软件操作说明。", "数据备份说明。", "现场通讯点位配置表。", "项目验收确认资料。",
  ], 205, 17, 39);
  subhead(s, ctx, "十一、方案说明", 535);
  text(s, ctx, "本方案根据当前已确认的最终设计稿和双方前期沟通内容编制，作为软件功能确认、现场实施和后续验收的沟通依据。", 62, 575, 1120, 42, 17);
  text(s, ctx, "硬件改造、信号采集、现场接线和设备选型另行编制专项方案。本软件方案重点说明监控页面、数据记录、配方步骤和软件判断逻辑。", 62, 630, 1120, 42, 17);
  return s;
}

const pages = [cover, page02, page03, page04, page05, page06, page07, page08, page09, page10, page11, page12, page13, page14, page15, page16, page17, page18, page19, page20, page21, page22, page23, page24];
export function renderSlide(number, presentation, ctx) {
  return pages[number - 1](presentation, ctx);
}
