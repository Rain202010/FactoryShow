import QtQuick
import "../components"

Item {
    id: root
    property string selectedCode: "RC-25-1"
    Rectangle { anchors.fill: parent; color: "#F6F9FD" }
    ReactorSidebar {
        id: sidebar
        x: 16
        y: 18
        height: parent.height - 36
        selectedCode: root.selectedCode
        onSelected: function(code) {
            root.selectedCode = code
            controller.queryTrend(code, range.selectedHours)
        }
    }
    TimeRangeBar {
        id: range
        x: 232
        y: 18
        width: parent.width - 248
        onQuery: function(hours) { controller.queryTrend(root.selectedCode, hours) }
    }
    TrendChart {
        x: 232; y: 104; width: parent.width - 248; height: 265
        title: "重量（kg）"; fieldName: "weight"; lineColor: "#176BF0"
    }
    TrendChart {
        x: 232; y: 382; width: parent.width - 248; height: 265
        title: "温度（°C）"; fieldName: "temperature"; lineColor: "#F0443A"
    }
    TrendChart {
        x: 232; y: 660; width: parent.width - 248; height: parent.height - 678
        title: "搅拌启停状态图"; fieldName: "mixing"; lineColor: "#176BF0"; stateChart: true
    }
    Component.onCompleted: controller.queryTrend(selectedCode, 1)
}
