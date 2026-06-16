export async function slide10(presentation, ctx) {
  const slide = presentation.slides.add();
  await ctx.addImage(slide, { path: "/Users/rain/Documents/荣河工厂项目/需求梳理PPT合理分页/images/slide-10.png", x: 0, y: 0, w: 1280, h: 720, fit: "fill", alt: "" });
  return slide;
}
