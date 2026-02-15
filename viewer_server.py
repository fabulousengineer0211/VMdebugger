"""
VMdebugger Viewer Server
A simple web server that serves the trace viewer UI
"""

import os
import json
import shutil
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

class ViewerHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        
        # API endpoint to list trace files
        if parsed_path.path == '/api/traces':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            traces_dir = 'traces'
            traces = []
            
            if os.path.exists(traces_dir):
                # Walk through traces directory and subdirectories
                for root, dirs, files in os.walk(traces_dir):
                    for filename in files:
                        if filename.endswith('.json'):
                            filepath = os.path.join(root, filename)
                            relative_path = os.path.relpath(filepath, traces_dir)
                            
                            try:
                                # Get file stats
                                stat = os.stat(filepath)
                                size = stat.st_size
                                
                                # Read trace to get name and status
                                with open(filepath, 'r') as f:
                                    trace_data = json.load(f)
                                
                                # Count steps and failures
                                total_steps = len(trace_data.get('steps', []))
                                failed_steps = sum(1 for step in trace_data.get('steps', []) 
                                                 if step.get('status') == 'failed')
                                
                                traces.append({
                                    'filename': filename,
                                    'relative_path': relative_path,
                                    'name': trace_data.get('name', 'Unknown'),
                                    'start_time': trace_data.get('start_time', ''),
                                    'total_steps': total_steps,
                                    'failed_steps': failed_steps,
                                    'size': size
                                })
                            except Exception as e:
                                print(f"Error reading {filepath}: {e}")
                
                # Sort by start_time descending (newest first)
                traces.sort(key=lambda x: x['start_time'], reverse=True)
            
            self.wfile.write(json.dumps({'traces': traces}).encode())
            return
        
        # API endpoint to get specific trace
        elif parsed_path.path.startswith('/api/trace/'):
            relative_path = parsed_path.path.replace('/api/trace/', '').replace('%2F', '/')
            filepath = os.path.join('traces', relative_path)
            
            if os.path.exists(filepath):
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                with open(filepath, 'r') as f:
                    self.wfile.write(f.read().encode())
            else:
                self.send_response(404)
                self.end_headers()
            return
        
        # Serve viewer.html as index
        elif parsed_path.path == '/' or parsed_path.path == '/index.html':
            self.path = '/viewer.html'
        
        # Serve other files normally
        return SimpleHTTPRequestHandler.do_GET(self)
    
    def do_DELETE(self):
        """Handle DELETE requests for traces and directories"""
        parsed_path = urlparse(self.path)
        
        # API endpoint to delete a trace file
        if parsed_path.path.startswith('/api/delete/file/'):
            relative_path = parsed_path.path.replace('/api/delete/file/', '').replace('%2F', '/').replace('%5C', '\\')
            filepath = os.path.join('traces', relative_path)
            
            try:
                if os.path.exists(filepath) and os.path.isfile(filepath):
                    os.remove(filepath)
                    print(f"[DELETE] Removed file: {filepath}")
                    
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(json.dumps({'success': True, 'message': 'File deleted'}).encode())
                else:
                    self.send_response(404)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(json.dumps({'success': False, 'message': 'File not found'}).encode())
            except Exception as e:
                print(f"[ERROR] Failed to delete file: {e}")
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({'success': False, 'message': str(e)}).encode())
            return
        
        # API endpoint to delete a date directory
        elif parsed_path.path.startswith('/api/delete/directory/'):
            date_dir = parsed_path.path.replace('/api/delete/directory/', '').replace('%2F', '/').replace('%5C', '\\')
            dirpath = os.path.join('traces', date_dir)
            
            try:
                if os.path.exists(dirpath) and os.path.isdir(dirpath):
                    shutil.rmtree(dirpath)
                    print(f"[DELETE] Removed directory: {dirpath}")
                    
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(json.dumps({'success': True, 'message': 'Directory deleted'}).encode())
                else:
                    self.send_response(404)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(json.dumps({'success': False, 'message': 'Directory not found'}).encode())
            except Exception as e:
                print(f"[ERROR] Failed to delete directory: {e}")
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({'success': False, 'message': str(e)}).encode())
            return
        
        # Invalid endpoint
        self.send_response(404)
        self.end_headers()

def start_viewer(port=8000):
    """Start the viewer web server"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, ViewerHandler)
    
    print("=" * 60)
    print("VMdebugger Viewer")
    print("=" * 60)
    print(f"\n[SERVER] Starting on http://localhost:{port}")
    print(f"[INFO] Open your browser and go to: http://localhost:{port}")
    print(f"[INFO] Press Ctrl+C to stop\n")
    print("=" * 60)
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n[SERVER] Shutting down...")
        httpd.shutdown()

if __name__ == '__main__':
    start_viewer()
