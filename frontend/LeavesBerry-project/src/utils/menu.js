import { pageState } from "./page"

export const menuFuc = {
    toggleMenu() {   
        pageState.isMenuClosed = !pageState.isMenuClosed
        console.log(pageState.isMenuClosed)
    }
}