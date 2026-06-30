import re

def inject_error_boundary():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/index.html'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    eb_code = """
        class ErrorBoundary extends React.Component {
            constructor(props) {
                super(props);
                this.state = { hasError: false, error: null, info: null };
            }
            static getDerivedStateFromError(error) {
                return { hasError: true, error };
            }
            componentDidCatch(error, info) {
                console.error("ErrorBoundary caught an error", error, info);
                this.setState({ info });
            }
            render() {
                if (this.state.hasError) {
                    return (
                        <div style={{ padding: '40px', background: 'red', color: 'white' }}>
                            <h1>React Crashed!</h1>
                            <p>{this.state.error && this.state.error.toString()}</p>
                            <pre>{this.state.info && this.state.info.componentStack}</pre>
                        </div>
                    );
                }
                return this.props.children;
            }
        }
    """
    
    if 'class ErrorBoundary' not in content:
        # inject before function App()
        content = content.replace("function App() {", eb_code + "\n        function App() {")

    # wrap <App /> in root.render
    old_render = "root.render(<App />);"
    new_render = "root.render(<ErrorBoundary><App /></ErrorBoundary>);"
    
    if old_render in content:
        content = content.replace(old_render, new_render)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Injected ErrorBoundary successfully!")
    else:
        print("Could not find old_render")

inject_error_boundary()
