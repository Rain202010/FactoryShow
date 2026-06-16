import QtQuick
import QtQuick.Layouts

Rectangle {
    height: 64
    radius: 7
    color: "#F7FAFF"
    border.color: "#C9D9F1"

    RowLayout {
        anchors.fill: parent
        anchors.leftMargin: 26
        anchors.rightMargin: 26
        spacing: 22
        Text { text: "◷  采样周期：1 秒"; color: "#1450B4"; font.pixelSize: 16; font.bold: true }
        Rectangle { width: 1; height: 32; color: "#C4D4EC" }
        Text {
            text: "▦  数据库： " + controller.databaseStatus + "（SQLite）"
            color: controller.databaseStatus === "正常" ? "#1450B4" : "#D63B3B"
            font.pixelSize: 16
            font.bold: true
        }
        Rectangle { width: 1; height: 32; color: "#C4D4EC" }
        Text { text: "▤  最近记录：" + controller.lastRecord; color: "#1450B4"; font.pixelSize: 16; font.bold: true }
        Item { Layout.fillWidth: true }
        Rectangle { width: 1; height: 32; color: "#C4D4EC" }
        Text {
            text: "⌁  通信：" + controller.communicationStatus
            color: controller.communicationStatus === "正常" ? "#187B42" : "#D63B3B"
            font.pixelSize: 16
            font.bold: true
        }
    }
}
