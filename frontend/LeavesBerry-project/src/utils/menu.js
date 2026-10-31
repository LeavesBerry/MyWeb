import { pageState } from "./page"
import { du } from "./base"

export const menuModule = {
    toggleMenu() {
        if (pageState.isMenuClosed) {
            pageState.leftUp = { transform: 'scale(0.8)' }
            pageState.leftDown = { transform: `translateY(317px) scale(0.8)` }
            pageState.rightUp = { transform: `translateX(203px) scale(0.8)` }
            pageState.rightDown = { transform: `translate(203px, 317px) scale(0.8)` }
            pageState.menuBox = { zIndex: '21', opacity: '1', transform: 'scale(0.8,0.8)' }
        } else {
            pageState.leftUp = {}
            pageState.leftDown = {}
            pageState.rightUp = {}
            pageState.rightDown = {}
            pageState.menuBox = { zIndex: '23', opacity: '0' }
        }
        pageState.isMenuClosed = !pageState.isMenuClosed
    }
}