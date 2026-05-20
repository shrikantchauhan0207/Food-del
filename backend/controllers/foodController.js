import fs from 'fs'
import path from 'path'
import foodModel from '../models/foodModel.js'

//add food item
const addFood = async (req, res) => {
    try {
        // Check if image file is uploaded
        if (!req.file) {
            return res.json({ success: false, message: 'Please upload an image' })
        }

        // Validate required fields
        if (!req.body.name || !req.body.description || !req.body.price || !req.body.category) {
            // Delete uploaded file if validation fails
            fs.unlink(req.file.path, (err) => {
                if (err) console.log('Error deleting file:', err)
            })
            return res.json({ success: false, message: 'All fields (name, description, price, category) are required' })
        }

        // Store the file path relative to the server (for serving via /images endpoint)
        const image_filepath = `${req.file.filename}`

        const food = new foodModel({
            name: req.body.name,
            description: req.body.description,
            price: req.body.price,
            category: req.body.category,
            image: image_filepath
        })

        await food.save()
        res.json({ success: true, message: 'Food Added', data: food })
    } catch (error) {
        // Delete uploaded file if database save fails
        if (req.file) {
            fs.unlink(req.file.path, (err) => {
                if (err) console.log('Error deleting file:', err)
            })
        }
        console.log('Error adding food:', error)
        res.json({ success: false, message: 'Error adding food item' })
    }
}

// All food list

const listFood = async (req,res) =>{
    try {
        const foods = await foodModel.find({});
        res.json({success:true,data:foods})
    } catch (error) {
        console.log(error)
        res.json({success:false, message:'Error'})
    }
}

// remove food item
const removeFood = async (req, res) => {
    try {
        // Validate food ID
        if (!req.body.id) {
            return res.json({ success: false, message: 'Food ID is required' })
        }

        const food = await foodModel.findById(req.body.id)
        if (!food) {
            return res.json({ success: false, message: 'Food item not found' })
        }

        // Delete the image file from uploads directory
        if (food.image) {
            const imagePath = food.image // This is stored as 'uploads/filename'
            fs.unlink(imagePath, (err) => {
                if (err && err.code !== 'ENOENT') {
                    console.log('Error deleting image file:', err)
                }
            })
        }

        await foodModel.findByIdAndDelete(req.body.id)
        res.json({ success: true, message: 'Food Removed' })
    } catch (error) {
        console.log('Error removing food:', error)
        res.json({ success: false, message: 'Error removing food item' })
    }
}

export {addFood, listFood, removeFood}