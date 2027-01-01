// What each plate does. `beats` holds how far each beat has played (0 to 1), `s` the seconds.
// Most of it follows the scroll, so it also runs backwards. Only idle motion (wind, lamps) follows the clock.
import { data } from './data.js'
import { foundations } from './foundations.js'
import { intelligence } from './intelligence.js'
import { interfaces } from './interface.js'
import { live } from './live.js'
import { maker } from './maker.js'
import { products } from './products.js'
import { workshop } from './workshop.js'

export const ACTS = { foundations, workshop, intelligence, data, interface: interfaces, live, products, maker }
