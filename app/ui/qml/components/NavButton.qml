import QtQuick
import QtQuick.Controls

Button {
    id: control
    property bool selected: false
    property string iconText: ""
    implicitWidth: 96
    implicitHeight: 72
    hoverEnabled: true

    background: Rectangle {
        radius: 7
        color: control.selected ? "#2376E8" : (control.hovered ? "#1C67CB" : "transparent")
        border.color: control.selected ? "#4D96F2" : "transparent"
    }
    contentItem: Column {
        spacing: 2
        anchors.centerIn: parent
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: control.iconText
            color: "white"
            font.pixelSize: 24
            font.bold: true
        }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: control.text
            color: "white"
            font.pixelSize: 16
            font.bold: control.selected
        }
    }
}
