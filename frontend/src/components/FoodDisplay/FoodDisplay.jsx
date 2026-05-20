import React, { useContext } from 'react'
import { StoreContext } from '../context/StoreContext'
import FoodItem from '../FoodItem/FoodItem'
import './FoodDisplay.css'

const FoodDisplay = ({category}) => {
    const [foods, setFoods] = React.useState([]);
    const {url, food_list, fetchFoodList} = useContext(StoreContext)
    fetchFoodList().then((data)=>{
      setFoods([...food_list, ...data.data]);
      
    }).catch((err)=>{
      console.log(err);
    })

  return (
    <div className='food-display' id='food-display'>
       <h3>Top Dishes near you</h3>
       <div className="food-display-list">
        {foods.map((item,index)=>{
          // {console.log(category,item.category);}
          if(category==="All" || category===item.category){
            return <FoodItem key={index} id={item._id } name={item.name} description={item.description} price={item.price} image={url + "/images/" + item.image}/>
          }
        })}
       </div>
    </div>
  )
}

export default FoodDisplay
