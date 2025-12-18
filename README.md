# 24125016 Exercise LAB 05 REPORT

## Template
I adapted this template from Github Codespaces

## AI Usages
- Github Copilot (Claude Haiku 4.5), 10:40, prompt: "cải tiến website bạn đang có, sử dụng FastAPI và ngrok / pinggy.io / tailscale hoặc bất kì dịch vụ tunnel nào để biến hugging face thành backend phục vụ API. Tích hợp tính năng này vào website hiện có.". Student asked AI to code and the proofread the content of the codes to verify.

- Chat GPT 5 mini, 16:00, prompt: "In the App() function, first, when user enter the app, open a box and blur the behind map. The box has a type area to type a name of a destination. After user click, "OK", open the map centered at that location. The box is then hiden to the left and can be reopened by clicking it". Student prompted for reference purposed, he observed and edited when needed.

- Chat GPT 5 mini, 16:30, prompt: "Sau khi hiện lên destination, mark lên 2 khách sạn, 1 nhà hàng, 1 quán cà phê, 1 công viên với marker màu vàng". Student prompted for reference purposed, he observed and edited when needed.

- Chat GPT 5 mini, 16:45, prompt: "Số lượng khách sạn hiển thị giờ còn 1, hiển thị 1 nhà thờ/nhà chùa/nơi tính ngưỡng". Student prompted for reference purposed, he observed and edited when needed.

- Grok Code Fast 1, 17:40, prompt: "Trong hàm geocodeDestination, hãy tách phần truy vấn tọa độ từ API ra thành một file python riêng và xem nó như backend, sau đó rồi nối kết quả từ hàm trong file python vào hàm geocodeDestination này". Student prompted and then proof read to better understand what AI done.

- Grok Code Fast 1, 17:45, prompt: "Also split the API call in fetchWeather into geocode.py. And then reconnect by make a call to the backend.". Student prompted and then proof read to better understand what AI done.

- Grok Code Fast 1, 18:00, prompt: "Also split this function into python and then connect the python with the jsx: fetchPlaces". Student prompted and then proof read to better understand what AI done.

# GitHub Codespaces ♥️ React

Welcome to your shiny new Codespace running React! We've got everything fired up and running for you to explore React.

You've got a blank canvas to work on from a git perspective as well. There's a single initial commit with the what you're seeing right now - where you go from here is up to you!

Everything you do here is contained within this one codespace. There is no repository on GitHub yet. If and when you’re ready you can click "Publish Branch" and we’ll create your repository and push up your project. If you were just exploring then and have no further need for this code then you can simply delete your codespace and it's gone forever.

This project was bootstrapped for you with [Vite](https://vitejs.dev/).

## Available Scripts

In the project directory, you can run:

### `npm start`

We've already run this for you in the `Codespaces: server` terminal window below. If you need to stop the server for any reason you can just run `npm start` again to bring it back online.

Runs the app in the development mode.\
Open [http://localhost:3000/](http://localhost:3000/) in the built-in Simple Browser (`Cmd/Ctrl + Shift + P > Simple Browser: Show`) to view your running application.

The page will reload automatically when you make changes.\
You may also see any lint errors in the console.

### `npm test`

Launches the test runner in the interactive watch mode.\
See the section about [running tests](https://facebook.github.io/create-react-app/docs/running-tests) for more information.

### `npm run build`

Builds the app for production to the `build` folder.\
It correctly bundles React in production mode and optimizes the build for the best performance.

The build is minified and the filenames include the hashes.\
Your app is ready to be deployed!

See the section about [deployment](https://facebook.github.io/create-react-app/docs/deployment) for more information.

## Learn More

You can learn more in the [Vite documentation](https://vitejs.dev/guide/).

To learn Vitest, a Vite-native testing framework, go to [Vitest documentation](https://vitest.dev/guide/)

To learn React, check out the [React documentation](https://reactjs.org/).

### Code Splitting

This section has moved here: [https://sambitsahoo.com/blog/vite-code-splitting-that-works.html](https://sambitsahoo.com/blog/vite-code-splitting-that-works.html)

### Analyzing the Bundle Size

This section has moved here: [https://github.com/btd/rollup-plugin-visualizer#rollup-plugin-visualizer](https://github.com/btd/rollup-plugin-visualizer#rollup-plugin-visualizer)

### Making a Progressive Web App

This section has moved here: [https://dev.to/hamdankhan364/simplifying-progressive-web-app-pwa-development-with-vite-a-beginners-guide-38cf](https://dev.to/hamdankhan364/simplifying-progressive-web-app-pwa-development-with-vite-a-beginners-guide-38cf)

### Advanced Configuration

This section has moved here: [https://vitejs.dev/guide/build.html#advanced-base-options](https://vitejs.dev/guide/build.html#advanced-base-options)

### Deployment

This section has moved here: [https://vitejs.dev/guide/build.html](https://vitejs.dev/guide/build.html)

### Troubleshooting

This section has moved here: [https://vitejs.dev/guide/troubleshooting.html](https://vitejs.dev/guide/troubleshooting.html)
