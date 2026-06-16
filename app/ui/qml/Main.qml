import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "components"
import "pages"

ApplicationWindow {
    id: window
    visible: true
    width: 1536
    height: 1024
    minimumWidth: 1200
    minimumHeight: 760
    title: "反应釜监控"
    color: "#F5F8FD"
    property int currentPage: 0
    property bool calibrationMode: false

    ColumnLayout {
        anchors.fill: parent
        spacing: 0
        TopBar {
            Layout.fillWidth: true
            currentPage: window.currentPage
            onNavigate: function(page) { window.currentPage = page }
        }
        StackLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            currentIndex: window.currentPage
            MonitorGroup25Page { calibrationMode: window.calibrationMode }
            MonitorGroup5Page { calibrationMode: window.calibrationMode }
            TrendPage {}
            RecordPage {}
            RecipePage {}
        }
    }

    Rectangle {
        visible: controller.notification.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        y: 106
        width: Math.min(620, notice.implicitWidth + 50)
        height: 48
        radius: 6
        color: "#173F82"
        opacity: 0.94
        z: 100
        Text {
            id: notice
            anchors.centerIn: parent
            text: controller.notification
            color: "white"
            font.pixelSize: 15
        }
    }

    Rectangle {
        visible: window.currentPage === 0 || window.currentPage === 1
        anchors.right: parent.right
        anchors.rightMargin: 20
        y: 105
        width: window.calibrationMode ? 330 : 118
        height: window.calibrationMode ? 124 : 42
        radius: 6
        color: "#FFFFFF"
        border.color: window.calibrationMode ? "#1D67E8" : "#B8CAE7"
        border.width: 1
        z: 90

        Text {
            visible: !window.calibrationMode
            anchors.centerIn: parent
            text: "管线标定"
            color: "#1851AD"
            font.pixelSize: 15
            font.bold: true
        }
        MouseArea {
            visible: !window.calibrationMode
            anchors.fill: parent
            cursorShape: Qt.PointingHandCursor
            onClicked: window.calibrationMode = true
        }

        Column {
            visible: window.calibrationMode
            anchors.fill: parent
            anchors.margins: 12
            spacing: 10
            Text {
                text: "拖动第一台反应釜上的 1–7 号点，对准入口。"
                color: "#264A82"
                font.pixelSize: 13
            }
            Row {
                spacing: 8
                Repeater {
                    model: [
                        ["保存", "#1768E8", "save"],
                        ["恢复默认", "#61738D", "reset"],
                        ["退出", "#FFFFFF", "exit"]
                    ]
                    Rectangle {
                        required property var modelData
                        width: modelData[2] === "reset" ? 88 : 64
                        height: 34
                        radius: 4
                        color: modelData[1]
                        border.color: "#AFC3E4"
                        Text {
                            anchors.centerIn: parent
                            text: modelData[0]
                            color: modelData[2] === "exit" ? "#244F91" : "white"
                            font.pixelSize: 13
                        }
                        MouseArea {
                            anchors.fill: parent
                            cursorShape: Qt.PointingHandCursor
                            onClicked: {
                                if (modelData[2] === "save")
                                    controller.saveDiagramLayout()
                                else if (modelData[2] === "reset")
                                    controller.resetDiagramLayout()
                                else
                                    window.calibrationMode = false
                            }
                        }
                    }
                }
            }
        }
    }

    Shortcut {
        sequence: "F2"
        onActivated: {
            if (window.currentPage === 0 || window.currentPage === 1)
                window.calibrationMode = !window.calibrationMode
        }
    }
}
